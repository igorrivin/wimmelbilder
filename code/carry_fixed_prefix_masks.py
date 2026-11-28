#!/usr/bin/env python3
"""Exact unknown-multiplicand counts with a supplied fixed selector prefix.

The terminal factor equation and the sum over unfixed selector prefixes
are outside this interface. All accepted words have one reconstructed
carry trajectory for the specified low public/selector digits.
"""
DEFAULT_CAPS=dict(max_word_bits=4096,max_masks=256,max_steps=2000000000)


class ResourceLimit(Exception):
    pass


class Meter:
    def __init__(self,caps=None):
        self.caps=dict(DEFAULT_CAPS)
        if caps:
            if set(caps)-set(self.caps): raise ValueError('unknown cap')
            self.caps.update(caps)
        if any(type(v) is not int or v<0 for v in self.caps.values()):
            raise ValueError('nonnegative integer caps required')
        self.work=dict(steps=0)
    def tick(self,name,amount=1):
        self.work[name]=self.work.get(name,0)+amount
        self.work['steps']+=amount
        if self.work['steps']>self.caps['max_steps']: raise ResourceLimit('steps')
    def arithmetic(self,*values):
        self.tick('integer_operand_bit_proxy',sum(max(1,abs(x).bit_length()) for x in values))
    def inverse(self,value,bits):
        self.tick('inverse_operand_bit_proxy',max(1,bits)**2)
        return pow(value,-1,1 << bits)


def ceil_div(value,denominator):
    return -((-value)//denominator)


def count_below(bound,width,pins,meter):
    """Count 0<=z<bound with supplied digit pins in a finite binary word."""
    free=[0]
    for bit in range(width):
        meter.tick('digit_dp_preparation',max(1,bit.bit_length()))
        free.append(free[-1]+int(bit not in pins))
    answer=0
    for bit in range(width-1,-1,-1):
        meter.tick('digit_dp_bit_proxy',max(1,bound.bit_length(),answer.bit_length(),width))
        digit=(bound >> bit)&1
        fixed=pins.get(bit)
        if digit:
            if fixed != 1: answer += 1 << free[bit]
            if fixed == 0: break
        elif fixed == 1:
            break
    return answer


def acquire(t,v,c,lower,upper,*,word_bits,state_intervals=(),state_low_prefixes=(),
            factor_pins=None,caps=None):
    """Return an exact count/descriptor or a resource exit without a count.

state_intervals entries: (j,L,U), requiring L<=C_j<U.
state_low_prefixes entries: (j,u,d), requiring C_j mod2^u=d.
factor_pins maps ordinary least-significant bit positions to 0/1.
"""
    meter=Meter(caps)
    if any(type(x) is not int for x in (t,v,c,lower,upper,word_bits)):
        raise ValueError('integer parameters required')
    if word_bits<1 or not 1<=t<=word_bits or not 1<=lower<=upper:
        raise ValueError('invalid word width, selector length, or positive interval')
    pins={} if factor_pins is None else factor_pins
    if not isinstance(pins,dict): raise ValueError('factor_pins must be a dictionary')
    result=dict(t=t,v=v,c=c,lower=lower,upper=upper,word_bits=word_bits,
                caps=meter.caps,stage='input',work=meter.work)
    def empty(reason):
        return dict(result,status='complete',count=0,empty_reason=reason,descriptor=None)
    try:
        if word_bits>meter.caps['max_word_bits']: raise ResourceLimit('word_bits')
        if len(state_intervals)+len(state_low_prefixes)+len(pins)>meter.caps['max_masks']:
            raise ResourceLimit('masks')
        meter.tick('input_word_bound_bit_proxy',word_bits+1)
        ceiling=1 << word_bits
        modulus=1 << t
        if upper>ceiling or not 0<v<modulus or not 0<c<modulus or not(v&1 and c&1):
            raise ValueError('bounded odd public/selector prefixes and factor interval required')
        for item in state_intervals:
            if len(item)!=3 or any(type(x) is not int for x in item):
                raise ValueError('invalid state interval tuple')
            j,L,U=item
            meter.arithmetic(j,L,U)
            if not 0<=j<=t or not 0<=L<=U<=ceiling:
                raise ValueError('state interval outside declared word/row bounds')
        for item in state_low_prefixes:
            if len(item)!=3 or any(type(x) is not int for x in item):
                raise ValueError('invalid state low-prefix tuple')
            j,u,d=item
            meter.arithmetic(j,u,d)
            if not 0<=j<=t or not 0<=u<=word_bits:
                raise ValueError('state pin index outside declared word/row bounds')
            meter.tick('input_pin_modulus_bit_proxy',u+1)
            if not 0<=d<(1 << u): raise ValueError('invalid state pin residue')
        for bit,value in pins.items():
            if type(bit) is not int or type(value) is not int or not 0<=bit<word_bits or value not in (0,1):
                raise ValueError('factor pin outside declared word bounds')
            meter.arithmetic(bit,value)
        result.update(state_intervals=[list(x) for x in state_intervals],
                      state_low_prefixes=[list(x) for x in state_low_prefixes],
                      factor_pins=[list(x) for x in sorted(pins.items())],stage='base_progression')
        inverse=meter.inverse(c,t)
        meter.arithmetic(v,inverse)
        a0=(v*inverse)%modulus
        klo=max(0,ceil_div(lower-a0,modulus))
        khi=ceil_div(upper-a0,modulus)
        meter.arithmetic(lower,upper,a0,modulus,klo,khi)
        result['a0']=a0
        states={0:(0,0)}
        def state(j):
            if j not in states:
                meter.tick('state_prefix_mask_bit_proxy',j+1)
                mask=(1 << j)-1
                cj,vj=c&mask,v&mask
                meter.arithmetic(a0,cj,vj)
                numerator=a0*cj-vj
                assert numerator>=0 and numerator%(1 << j)==0
                base=numerator >> j
                slope=cj << (t-j)
                meter.arithmetic(base,slope)
                states[j]=(base,slope)
            return states[j]
        result['stage']='state_intervals'
        for j,L,U in state_intervals:
            base,slope=state(j)
            if not slope:
                if not L<=base<U: return empty('constant_state_interval')
            else:
                meter.arithmetic(L,U,base,slope)
                klo=max(klo,ceil_div(L-base,slope))
                khi=min(khi,ceil_div(U-base,slope))
        if klo>=khi: return empty('empty_parameter_interval')
        residue,power=0,0
        result['stage']='state_low_prefixes'
        for j,u,d in state_low_prefixes:
            base,slope=state(j)
            meter.tick('state_pin_modulus_bit_proxy',u+1)
            if j==0:
                if d: return empty('initial_state_low_prefix')
                continue
            e=t-j
            if u<=e:
                if base% (1 << u) != d: return empty('constant_state_low_prefix')
                continue
            meter.arithmetic(d,base)
            difference=d-base
            if difference%(1 << e): return empty('state_low_prefix_divisibility')
            newpower=u-e
            odd=slope >> e
            inv=meter.inverse(odd,newpower)
            meter.arithmetic(difference,inv)
            newresidue=((difference >> e)*inv)%(1 << newpower)
            common=min(power,newpower)
            meter.tick('nested_congruence_bit_proxy',max(power,newpower)+1)
            if (residue-newresidue)%(1 << common): return empty('incompatible_state_low_prefixes')
            if newpower>power:
                residue,power=newresidue,newpower
        step=1 << power
        meter.arithmetic(klo,khi,residue,step)
        zlo=max(0,ceil_div(klo-residue,step))
        zhi=ceil_div(khi-residue,step)
        if zlo>=zhi: return empty('empty_progression_intersection')
        factor_base=a0+(residue << t)
        exponent=t+power
        meter.arithmetic(factor_base,exponent,zlo,zhi)
        assert factor_base>0 and factor_base.bit_length()<=exponent
        width=zhi.bit_length()
        zpins={}
        result['stage']='factor_digit_pins'
        for bit,value in sorted(pins.items()):
            meter.tick('factor_pin_transport_bit_proxy',max(1,factor_base.bit_length(),bit+1))
            if bit<exponent:
                if (factor_base >> bit)&1 != value: return empty('fixed_factor_bit')
            else:
                target=bit-exponent
                if target>=width:
                    if value: return empty('factor_bit_above_range')
                else:
                    zpins[target]=value
        result['stage']='digit_count'
        rank_offset=count_below(zlo,width,zpins,meter)
        count=count_below(zhi,width,zpins,meter)-rank_offset
        if not count: return empty('factor_digit_count_zero')
        meter.tick('descriptor_digit_indices',width)
        free=[i for i in range(width) if i not in zpins]
        fixed=sum(value << bit for bit,value in zpins.items())
        descriptor=dict(a0=a0,k_interval=[klo,khi],k_residue=residue,k_modulus_exponent=power,
                        z_interval=[zlo,zhi],factor_base=factor_base,factor_step_exponent=exponent,
                        z_width=width,z_pins=[list(x) for x in sorted(zpins.items())],
                        free_positions=free,fixed_word=fixed,rank_offset=rank_offset,
                        state_forms=[dict(j=j,base=b,slope=s) for j,(b,s) in sorted(states.items())])
        meter.tick('descriptor_integer_bit_proxy',sum(max(1,x.bit_length()) for x in
                   (a0,klo,khi,residue,power,zlo,zhi,factor_base,exponent,count,rank_offset,fixed))
                   +sum(max(1,i.bit_length()) for i in free)
                   +sum(max(1,b.bit_length())+max(1,s.bit_length()) for b,s in states.values()))
        return dict(result,status='complete',count=count,descriptor=descriptor,stage='complete')
    except ResourceLimit as error:
        return dict(result,status='resource_limit',reason=str(error))


def unrank(acquired,rank,*,caps=None):
    """Exact distinct-factor-word unranking; no divisibility/factor test."""
    if acquired.get('status')!='complete' or type(rank) is not int or not 0<=rank<acquired.get('count',0):
        raise ValueError('completed nonempty descriptor and valid rank required')
    meter=Meter(caps)
    result=dict(rank=rank,work=meter.work,caps=meter.caps,stage='unranking')
    try:
        descriptor=acquired['descriptor']
        if acquired['word_bits']>meter.caps['max_word_bits']: raise ResourceLimit('word_bits')
        meter.arithmetic(rank,descriptor['rank_offset'])
        index=rank+descriptor['rank_offset']
        z=descriptor['fixed_word']
        for position,bit in enumerate(descriptor['free_positions']):
            meter.tick('unrank_digit_bit_proxy',max(1,index.bit_length(),bit+1))
            z |= ((index >> position)&1) << bit
        lo,hi=descriptor['z_interval']
        assert lo<=z<hi
        exponent=descriptor['factor_step_exponent']
        meter.arithmetic(z,exponent,descriptor['factor_base'])
        a=descriptor['factor_base']+(z << exponent)
        assert acquired['lower']<=a<acquired['upper']
        return dict(result,status='complete',a=a,z=z,stage='complete')
    except ResourceLimit as error:
        return dict(result,status='resource_limit',reason=str(error))
