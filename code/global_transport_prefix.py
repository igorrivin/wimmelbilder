"""Bounded literal-coordinate experiment for a promised distinct odd semiprime.

This finite oracle enumerates odd points; it is NOT a polynomial-width
coordinate compiler. No calls run on import. No factor is supplied or found.
"""
import bisect
import math

DEFAULT_CAPS = dict(max_input_bits=8, max_points=128, max_features=2048,
    max_basis=128, max_tensor_bits=16384, max_rows=20000,
    max_operations=100000000, max_bit_work=10**14, max_payload_bits=1000000000)


class Limit(Exception):
    pass


class Work:
    def __init__(self, caps):
        if caps is not None and (type(caps) is not dict or len(caps)>len(DEFAULT_CAPS)):
            raise ValueError('bounded cap dictionary required')
        self.caps=dict(DEFAULT_CAPS)
        for k,v in (caps or {}).items():
            if k not in self.caps or type(v) is not int or v<0 or v.bit_length()>64:
                raise ValueError('unknown or invalid cap')
            self.caps[k]=v
        if self.caps['max_input_bits']>8:
            raise ValueError('literal experiment supports at most eight input bits')
        self.data=dict(operations=0,bit_work=0,payload_bits=0,peak_payload_bits=0)
        self.rejected=None

    def bound(self,key,requested):
        if requested>self.caps[key]:
            self.rejected=dict(cap=key,requested=requested,limit=self.caps[key])
            raise Limit(key)

    def charge(self,key,amount=1,width=1):
        self.bound('max_operations',self.data['operations']+amount)
        cost=128*amount*(width+128)
        self.bound('max_bit_work',self.data['bit_work']+cost)
        self.data['operations']+=amount; self.data['bit_work']+=cost
        self.data[key]=self.data.get(key,0)+amount

    def retain(self,bits):
        self.bound('max_payload_bits',self.data['payload_bits']+bits)
        self.charge('storage_reservation',width=bits)
        self.data['payload_bits']+=bits
        self.data['peak_payload_bits']=max(self.data['peak_payload_bits'],self.data['payload_bits'])


class LinearRows:
    def __init__(self,work,width,proof_width):
        self.work=work; self.width=width; self.proof_width=proof_width; self.pivots={}; self.order=[]

    def reduce(self,v,value=0,proof=0):
        for p in reversed(self.order):
            self.work.charge('row_lookup',width=self.width+self.proof_width)
            if (v>>p)&1:
                w,b,c=self.pivots[p]
                self.work.charge('row_xor',width=self.width+self.proof_width)
                v^=w; value^=b; proof^=c
        return v,value,proof

    def add(self,v,value=0,proof=0):
        v,value,proof=self.reduce(v,value,proof)
        if not v:
            if value: raise ArithmeticError('inconsistent known values')
            return False
        self.work.retain(8*(self.width+self.proof_width+256))
        self.work.charge('pivot_insertion',len(self.order)+1,width=self.width+self.proof_width)
        p=v.bit_length()-1
        self.pivots[p]=(v,value,proof); bisect.insort(self.order,p)
        return True


def odd_extrema(lo,hi):
    first=lo|1; last=hi if hi%2 else hi-1
    return None if first>last else (first,last)


def geometry(N,work):
    h=N.bit_length(); work.bound('max_input_bits',h)
    K=1<<h; work.bound('max_points',K//2)
    work.retain(512*(6*h+K//2+32)*(h+128))
    work.charge('geometry_arithmetic',width=(h+128)**2)
    S=math.isqrt(N); cut=(2+S)//2+1; source=[]
    lo=2
    while lo<=S:
        hi=min(2*lo-1,S)
        if lo<cut<=hi: source.extend([(lo,cut-1),(cut,hi)])
        else: source.append((lo,hi))
        lo*=2
    windows=[((N+r-1)//r,N//l) for l,r in source]
    blo=(N+S-1)//S; bhi=N//2
    cuts=sorted({blo,bhi+1,*[x for l,r in windows for x in (l,r+1)]})
    target=[(l,r-1) for l,r in zip(cuts,cuts[1:]) if blo<=l<r<=bhi+1]
    endpoints=lambda cells: sorted({x for l,r in cells for x in (odd_extrema(l,r) or ())})
    scales={1}
    for x in endpoints(source):
        work.charge('source_endpoint_inverse',width=(h+128)**2)
        inv=pow(x,-1,K)
        for y in endpoints(target):
            work.charge('scale_acquisition',width=(h+128)**2)
            a=y*inv%K; scales.update((a,pow(a,-1,K)))
    scales=[1]+sorted(scales-{1})
    work.bound('max_features',len(scales)*(len(source)+len(target)))
    work.retain(512*(len(source)+len(target)+len(scales)+len(windows)+16)*(h+128))
    return dict(h=h,K=K,S=S,cut=cut,source=source,target=target,
        windows=windows,scales=scales,upper_coefficients=sum(1<<i for i,(l,r) in enumerate(source) if l>=cut))


def acquire(N,caps=None):
    """Initial upper-child relation under the distinct odd-semiprime promise.

    The promise provides the annular count-one value; this routine does not
    test it by factoring. Non-promised odd inputs may invalidate that premise.
    """
    work=Work(caps)
    cert=dict(geometry=None,features=[],basis_masks=[],base_dimension=None,
        known_rows=[],diagonal_terms=[],menus={})
    stage='input'
    try:
        if type(N) is not int or N<15 or N%2==0:
            return dict(schema='global-transport-prefix-v1',status='invalid',reason='promised input must be odd and at least 15',
                caps=work.caps,work=work.data,certificate=cert)
        work.bound('max_input_bits',N.bit_length())
        work.charge('input',width=N.bit_length())
        stage='geometry'; g=geometry(N,work); cert['geometry']=g
        K=g['K']; h=g['h']; cells=g['source']+g['target']; ns=len(g['source'])
        base_count=len(cells); points=K//2
        stage='features'; pivots={}; coordinates={}; feature_id={}
        for a in g['scales']:
            work.charge('scale_inverse',width=(h+128)**2)
            inv=pow(a,-1,K)
            for j,(lo,hi) in enumerate(cells):
                work.bound('max_features',len(cert['features'])+1)
                work.retain(8*(points+work.caps['max_basis']+h+256))
                mask=0
                for k,x in enumerate(range(1,K,2)):
                    work.charge('literal_feature_point',width=(h+128)**2)
                    if lo<=inv*x%K<=hi: mask|=1<<k
                v=mask; coeff=0
                while v:
                    work.charge('feature_elimination',width=points+work.caps['max_basis'])
                    p=v.bit_length()-1
                    if p not in pivots: break
                    pm,pc=pivots[p]; v^=pm; coeff^=pc
                if v:
                    d=len(cert['basis_masks']); work.bound('max_basis',d+1)
                    work.retain(16*(points+work.caps['max_basis']+128))
                    cert['basis_masks'].append(mask); pivots[v.bit_length()-1]=(v,coeff^(1<<d)); coeff=1<<d
                idx=len(cert['features']); feature_id[a,j]=idx; coordinates[idx]=coeff
                cert['features'].append(dict(scale=a,cell=j,mask=mask,coordinates=coeff))
            if a==1: cert['base_dimension']=len(cert['basis_masks'])
        d=len(cert['basis_masks']); work.bound('max_tensor_bits',d*d)
        stage='roots'; root_mask=0
        work.retain(16*(points+d+256))
        for k,x in enumerate(range(1,K,2)):
            work.charge('literal_root_point',width=(h+128)**2)
            if x*x%K==N%K: root_mask|=1<<k
        root_values=[]
        for f in cert['basis_masks']:
            work.charge('basis_root_value',width=points+128)
            root_values.append((f&root_mask).bit_count()%2)
        cert['root_mask']=root_mask; cert['basis_root_values']=root_values

        def terms_for_window(i):
            lo,hi=g['windows'][i]
            work.retain(512*(len(g['target'])+1)*(h+128))
            terms=[]
            for j,(l,r) in enumerate(g['target']):
                work.charge('window_atom_scan',width=h+128)
                if lo<=l and r<=hi: terms.append((feature_id[1,i],feature_id[1,ns+j]))
            return terms

        cert['diagonal_terms']=[terms_for_window(i) for i in range(ns)]

        def add_known(label,terms,value):
            work.bound('max_rows',len(cert['known_rows'])+1)
            work.charge('known_row_acquisition',len(terms)+1,width=h+128)
            work.retain(512*(len(terms)+1)*(h+128))
            cert['known_rows'].append(dict(label=label,terms=terms,value=value))

        stage='original_rows'
        add_known(dict(kind='promise'),[p for ts in cert['diagonal_terms'] for p in ts],1)
        for i,A in enumerate(g['source']):
            ae=odd_extrema(*A)
            for j,B in enumerate(g['target']):
                be=odd_extrema(*B); work.charge('range_zero_check',width=(h+128)**2)
                zero=ae is None or be is None
                if not zero:
                    low=ae[0]*be[0]; high=ae[1]*be[1]
                    zero=-((N-low)//K)>(high-N)//K
                if zero: add_known(dict(kind='range_zero',source=i,target=j),
                    [(feature_id[1,i],feature_id[1,ns+j])],0)
        cert['original_row_count']=len(cert['known_rows'])
        stage='transport_rows'
        for a in g['scales']:
            if a==1: continue
            work.charge('transport_inverse',width=(h+128)**2)
            inv=pow(a,-1,K)
            for i in range(ns):
                for j in range(len(g['target'])):
                    add_known(dict(kind='transport_difference',scale=a,source=i,target=j),
                        [(feature_id[1,i],feature_id[1,ns+j]),(feature_id[a,i],feature_id[inv,ns+j])],0)

        def alternating(terms,dim):
            vector=0; correction=0
            for fi,fj in terms:
                left=coordinates[fi]; right=coordinates[fj]
                assert left.bit_length()<=dim and right.bit_length()<=dim
                for i in range(dim):
                    work.charge('tensor_coefficient_scan',width=dim+128)
                    if not (left>>i)&1: continue
                    for j in range(dim):
                        work.charge('tensor_coefficient_scan',width=dim*dim+128)
                        if (right>>j)&1:
                            if i==j: correction^=root_values[i]
                            else: vector^=1<<(min(i,j)*dim+max(i,j))
            return vector,correction

        for name,dim,row_count in [('A',cert['base_dimension'],cert['original_row_count']),
                ('B',d,cert['original_row_count']),('C',d,len(cert['known_rows']))]:
            stage='menu_'+name
            work.retain(32*(dim*dim+row_count+ns+512))
            menu=dict(dimension=dim,row_count=row_count,inserted_rows=0,
                known_rank=0,relation_basis=[],target=None)
            cert['menus'][name]=menu
            rows=LinearRows(work,dim*dim,row_count)
            for index,row in enumerate(cert['known_rows'][:row_count]):
                vector,correction=alternating(row['terms'],dim)
                rows.add(vector,row['value']^correction,1<<index)
                menu['inserted_rows']+=1; menu['known_rank']=len(rows.pivots)
            reduced=[]; targets=LinearRows(work,dim*dim,ns+row_count)
            for i,terms in enumerate(cert['diagonal_terms']):
                vector,correction=alternating(terms,dim)
                residual,value,proof=rows.reduce(vector,correction,0)
                work.retain(8*(dim*dim+row_count+ns+256))
                reduced.append((residual,value,proof))
                r,b,c=targets.reduce(residual,value,(1<<i)|(proof<<ns))
                if r: targets.add(r,b,c)
                else:
                    work.retain(8*(ns+row_count+256))
                    menu['relation_basis'].append(dict(coefficients=c&((1<<ns)-1),value=b,known_coefficients=c>>ns))
            q=g['upper_coefficients']; residual=value=proof=0
            for i,(r,b,c) in enumerate(reduced):
                work.charge('target_combination',width=dim*dim+row_count)
                if (q>>i)&1: residual^=r; value^=b; proof^=c
            menu['target']=dict(readable=not residual,residual=residual,
                value=value if not residual else None,known_coefficients=proof if not residual else None)
            menu['relation_dimension']=len(menu['relation_basis']); menu['state']='complete'
        return dict(schema='global-transport-prefix-v1',status='complete',caps=work.caps,
            work=work.data,certificate=cert,menus=cert['menus'])
    except Limit as error:
        return dict(schema='global-transport-prefix-v1',status='resource_limit',reason=str(error),stage=stage,
            rejected_reservation=work.rejected,caps=work.caps,work=work.data,certificate=cert)
    except Exception as error:
        return dict(schema='global-transport-prefix-v1',status='internal_error',reason=repr(error)[:2048],stage=stage,
            caps=work.caps,work=work.data,certificate=cert)
