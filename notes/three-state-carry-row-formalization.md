# Checked three-state readout of a complete retained carry row

[ThreeStateCarryRow.lean](../formalization/Wimmelbilder/ThreeStateCarryRow.lean)
constructs the actual three-state transition described in
[the retained-row note](retained-carry-row-profile.md). It keeps the complete
multiplicand and both endpoint words. It does not assume a small affine
representation or a supplied final multiplication identity.

The state type has three constructors, representing

$$
                   (\sigma,c)=(0,0),(1,0),(1,1).
$$

For the public low bit $\nu$ and incoming-state low bit $C_0$, the actual
initial function produces
$\sigma=\nu\mathbin\oplus C_0$ and
$C_0+\sigma=\nu+2c_1$. The actual Boolean transition preserves $\sigma$
and satisfies

$$
                 2c_{i+1}+D_{i-1}=c_i+C_i+\sigma a_i.
$$

The local uniqueness theorem proves the converse within the three states:
an output bit and next state satisfying those equations are exactly the
function's output. A finite path theorem proves uniqueness of every state
and output along any supplied valid path.

The recursive run acquires a whole natural output word, including the last
carry as its high bit. A prefix-word bound proves its width. Telescoping the
actual transitions gives, with $a,C$ here denoting all bits above the low bit,

$$
 D=\mathrm{prefixWord}(C,n)+
       \sigma\,\mathrm{prefixWord}(a,n)+c_1.
$$

Combining this identity with the actual initial state yields

$$
 2D+\nu=C_0+2\,\mathrm{prefixWord}(C,n)+
             \sigma\bigl(1+2\,\mathrm{prefixWord}(a,n)\bigr).
$$

For any supplied natural endpoint, the original carry-row equation holds
if and only if that endpoint equals the recursively constructed output.
Thus the formal result preserves the whole endpoint word. The odd
multiplicand's leading-one condition may be added by restricting its
retained high bit; the checked identity holds more generally, including
the case with no high input bits.

The ordinary tensor interpretation uses the unique path to sum local
zero/one tensors exactly. The six-state guarded construction adjoins a
binary subtraction borrow. Its transition and comparison theorem already
exist in ComparatorBorrow.lean, but the combined six-state tensor,
contraction sum and construction-cost theorem are not newly formalized
here. Neither this module nor the retained-row lower-bound core proves a
bound for joining many rows sharing the multiplicand.

The target and unchanged registered umbrella passed session 53299,
exit status zero, with twelve reports using only standard axioms (several
use none), no warnings and no new dependency build. Draft 14222 failed
on an over-expanded Boolean prefix-bound proof; that proof was corrected
before the successful check. No numerical experiment ran. Root registered this as module 194. The updated umbrella passed session
90300, exit status zero, using the checked artifacts; this did not rebuild
all 194 registered modules.
