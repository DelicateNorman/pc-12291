# Work and verification log

26 December 2026 UTC. Read the question, Royle and Sokal's Appendix B, and Titov's pinned proof in submission 8684. The earlier result excludes equality at every height and controls possible exterior excess globally by a quantity of order inverse height at fixed branching. Our local theorem determines an approach scale and gives a strict exclusion for every fixed branching factor in a shrinking complex neighborhood. No global disk exclusion is claimed.

## Analytical checks

* The height-one graph has two vertices joined by parallel edges. Its prescribed-color counts have ratio zero. A tree of height $n$ therefore uses $m=n-1$ forward steps from zero. Simultaneous vanishing of both counts near $q=1-r$ is excluded by the recurrence. The terminal condition is $y_m=rp$. It differs from the location of the pole by one.
* A floating-point scan with binary branching reached large complex values on the unit multiplier circle. A direct orbit-norm bound of the size of the target would be inappropriate. Instead the proof keeps the complex angle and studies the parameter near multiplier one.
* The expansion at infinity can also be obtained by dividing the binomial expansion of $(1+1/(arx))^r$ by the same polynomial minus one and then by $a$. In particular the binary map in the $x$ coordinate is $x+1+1/[9(x+1/3)]$ at $p=1$. Forward and inverse real trajectories have the same sign on the logarithmic correction. Opposite signs would yield a spurious divergent term in the matching step.
* Here is a separate finite-sum check of the imaginary shift. For $p_0=e^{2\pi i/M}$ and $z=p_0^k$ the identity $1/[z(z-1)]=1/(z-1)-1/z$ gives $\sum_{k=1}^{M-1}1/[z(z-1)]=-(M-3)/2$ by pairing roots with their conjugates. Multiplying by $(p_0-1)p_0^{-2}$ gives the same limit $-i\pi$ as the integral in the proof. Removing both endpoint tails through $L-1$ changes this by $O(L/M)$ by the same pairing, with a single unpaired term of order $1/L$. This confirms the negative radial sign in (1).
* For the crossing argument the scaled parameter can be unbounded. We split off that case before taking subsequences with bounded parameter. The restart estimate requires less than one further turn, explaining the fixed gap $\eta$ from $4\pi$. The binary slit argument uses a real inverse-image property that fails for general branching. For larger branching we bound the imaginary parts of the nonprincipal predecessors followed by any number of principal inverse iterates. The logarithmic mean comparison avoids having to classify all the inverse branches. Only the imaginary part after iteration must be monotone in both initial coordinates in the indicated directions.
* For the three corners in the proof, independent complex ball arithmetic gives eighth-iterate imaginary parts below 0.321746, 0.347844 and 0.401291 respectively. The supplied checker uses rational intervals, with coordinate monotonicity and series tails, rather than complex library transcendental functions. The tall-tree limit uses only the three rounded upper bounds and the elementary tail estimate. The endpoints cover $r=3$, $4\le r\le5$ and $r\ge6$. We tested the sign of the imaginary shift by an independent forward integration and a reversed shift gave inconsistent radial offsets.

## Independent finite certificates

For $r=2,3,5,20$ and $n=101,401,1601$ we solved a forward-backward matching problem using 55 decimal digits. Independently the verifier iterates the original rational recurrence forward with 256-bit ball arithmetic. Write $F(p)=y_m(p)-rp$. On a square containing the disk of radius $h=10^{-32}$ around each center $b$, every denominator excludes zero. The chain rule supplies an enclosure for $F'$ there. We test

$$
 |F(b)|+h\sup|F'(p)-F'(b)| < h |F'(b)|.
$$

Integration along line segments and Rouché's theorem against $F'(b)(p-b)$ give one simple root in the disk. The omitted color-count denominator is nonzero because no pole occurs. This certifies the corresponding polynomial zero with multiplicity one. All disks lie strictly inside the proposed circle in normalized coordinates. Changing the height, branching, real coordinate or imaginary coordinate in the indicated control cases is rejected. These checks certify individual roots only. They do not enter the proof of the uniform asymptotic exclusions.
