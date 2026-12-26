---
title: "Chromatic roots at the first parabolic scale of complete leaf-joined trees"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-12291"
geometry: margin=23mm
fontsize: 11pt
---

# Results

Let the branching factor $r\ge2$ be fixed, the height be $n$, and $m=n-1$. For a chromatic root $q$ of the complete leaf-joined tree of [PC-12291](https://openrsi.foundation/openrsi-physics/commons/p/PC-012291/), put
$$
 p=(1-q)/r,\qquad s=\log p\ \text{near }p=1,\qquad c=\frac{r-1}{3(r+1)} .
$$
We choose the branch with $s=0$ at $p=1$. The proposed strict disk is $|p|<1$.

**Theorem 1.** The distance from $1-r$ to the nearest chromatic root is asymptotic to $2\pi r/m$. In fact there are conjugate roots for every sufficiently large height with
$$
 s=\pm\frac{2\pi i}{m}+O(m^{-2}),\qquad
 |q-1|=r-\frac{2\pi^2rc}{m^2}+o(m^{-2}).                             \tag{1}
$$

**Theorem 2.** For every fixed $r\ge2$ and $0<\eta<2\pi$, all chromatic roots with $m|s|\le4\pi-\eta$ lie strictly inside $|q-1|<r$ once $m$ is sufficiently large. Along **any** sequence of such roots as $m\to\infty$, $\operatorname{Im}s$ is eventually nonzero and every limit point $u$ of $\operatorname{Re}s/(\operatorname{Im}s)^2$ satisfies
$$
 |u+c/2|\le0.99\,c/2,\qquad u=-1/18\text{ if }r=2.                    \tag{2}
$$
The ratios are bounded. Thus the radial deficit throughout this window has order $m^{-2}$.

Royle and Sokal [1, Appendix B] prove accumulation at every point of the proposed boundary and pose Conjecture B.12. Titov [2] excludes equality at every height and bounds any exterior excess by $O_r(1/n)$. We give a local exclusion result and a sharp approach rate at the boundary point with multiplier one. This is a partial answer. The estimates do not exclude exterior roots in general.

# Recurrence and coordinates

With terminal colors fixed, let $A,B$ count colorings for equal and for specified distinct colors respectively. At height one these counts are $0,1$ since parallel edges just forbid equality. Each height increase sends
$$
 (A,B)\mapsto ((q-1)^rB^r,[A+(q-2)B]^r).
$$
The independent choices of the $r$ child colors and subtrees give these identities for positive integer $q\ge2$, hence as polynomial identities. The chromatic polynomial is $q[A+(q-1)B]$. Near $1-r$ the pair cannot vanish simultaneously by backward induction. Thus by [1, (B.11)] or the displayed formulas, the root condition is exactly
$$
 y_0=0,\quad y_{j+1}=f_p(y_j),\qquad
 f_p(y)=\left(1-\frac{y-1}{rp}\right)^{-r},\qquad y_m=rp,             \tag{3}
$$
using the Riemann sphere for $y=A/B$.

Put $a=(r+1)/(2r)$ and $x=1/[a(1-y)]$. Then
$$
 x_0=1/a,\quad x_{j+1}=G(p x_j),\qquad
 G(x)=\frac{1}{a[1-(1+1/(arx))^{-r}]}
     =x+1+\frac{c}{x}+O(|x|^{-2}).                                   \tag{4}
$$
The expansion is uniform outside a fixed disk by the binomial formula. The target $X_*(p)=1/[a(1-rp)]$ is bounded near $p=1$.

At $p=1$ denote the forward orbit by $x_j^+$. It increases to infinity since $f_1$ maps $[0,1)$ into itself and lies strictly above the tangent $y$ there. From the expansion, $x_j^+/j\to1$, then $x_j^+=j+O(\log j)$ by summing, then
$$
 x_j^+=j+c\log j+D_++O((1+\log j)/j)                                 \tag{5}
$$
for a real constant $D_+$. Indeed, after subtracting $j+c\log j$, the increments are $O((1+\log j)/j^2)$.

Starting at $y=r$ and repeatedly applying the inverse branch $y\mapsto1+r(1-y^{-1/r})$ at $p=1$ gives a decreasing sequence to one from above, by strict concavity and its tangent there. For its $x$ coordinates $x_j^-$ we have
$$
 x_j^-=-j+c\log j+D_-+O((1+\log j)/j) .                              \tag{6}
$$
The proof is identical with inverse expansion $x-1-c/x+O(|x|^{-2})$ at negative infinity. In particular $D_-$ is real.

# Before the first turn

Let $L_j=\sum_{h=0}^{j-1}p^h$ and $L_0=0$. If $s\to0$, $J\to\infty$, $J|s|$ is bounded and $J|\operatorname{Im}s|\le2\pi-\epsilon$ for fixed $\epsilon>0$, then
$$
 |L_j|\ge c_\epsilon j,\qquad x_j=L_j+O(1+\log j)
 \quad(1\le j\le J).                                                \tag{7}
$$
Constants may also depend on the bound on $J|s|$. Indeed $(e^z-1)/z$ with value one at zero has a positive minimum modulus on the indicated compact set. Use this with $z=js$ and $s$. For the second estimate start at a large fixed index $K$, where (5) and continuity give an error at most $C\log K$. As long as $|x_j|\ge c_\epsilon j/2$, iteration of (4) gives an error from the linear recursion bounded by $C'(\log K+\sum_{k=K}^{j-1}1/k)$, since all powers $p^h$ used here are bounded. For sufficiently large $K$ this excludes a first violation.

We also use a restart version. Suppose $p=\exp(2\pi i/M+o(1/M))$, $M\to\infty$. Start (4) at a possibly varying $x_0$ with large positive real part $D$, $D=o(M)$ and $|\operatorname{Im}x_0|\le D$. For $j\le(1-\epsilon)M$,
$$
 |x_j|\ge c'_\epsilon(D+j)                                          \tag{8}
$$
provided $D$ exceeds a sufficiently large constant. In fact $p^j x_0+L_j$ has this lower bound up to a constant. For $j$ at most a sufficiently small fraction of $M$ take real parts. For the other indices use $|L_j|\ge c_\epsilon j$ and $|p^j x_0|=o(M)$. The iteration error before a first failure of half the linear bound is at most $C_\epsilon\sum_{k<j}1/(D+k)$, which cannot cause failure for large $D$.

# One nearly complete turn

Here $M$ is a large integer and
$$
 p=\exp(2\pi i/M+\delta/M^2),\qquad |\delta|=o(M).
$$
We establish two estimates. If $\delta$ ranges over a fixed compact set, for large fixed integers $L$ and $M\to\infty$,
$$
 x_{M-L}=-L+c\log L+D_++\frac{\delta}{2\pi i}-i\pi c
          +O((1+\log L)/L)+o_M(1).                                  \tag{9}
$$
The estimates are uniform in that set and the iterates up to this index have no poles there. If instead $|\delta|\to\infty$, take $L=\lceil100|\delta|\rceil$. Then
$$
 x_{M-L}=-L+\frac{\delta}{2\pi i}+o(L).                              \tag{10}
$$
The imaginary constant in (9) results from cancellation between the early and late parts of a sum. We give details since an absolute bound on that sum would lose the required scale.

Write $d_j=\min(j,M-j)$ and take $L\ge100(1+|\delta|)$ in the bounded case. In both cases $|L_j|\ge c_0 d_j$ for $1\le j\le M-L$. Indeed for $p_0=e^{2\pi i/M}$ we have $|p_0^j-1|\ge4d_j/M$ and $|p^j-p_0^j|\le2j|\delta|/M^2$. The same bound applies along the segment from zero to $\delta$ in the parameter.

Fix a large integer $K\le L$ and set
$$
 S_j=\sum_{k=K}^{j-1}\frac{p^{-k-2}}{L_k},\qquad K\le j\le M-L .
$$
We claim $S_j=O(1+\log d_j)$ uniformly. Replacing $p$ by $p_0$ costs at most
$$
 C|\delta|\sum_{k=K}^{j-1}
 \left(\frac1{M d_k}+\frac{k}{M d_k^2}\right) .                      \tag{11}
$$
This follows by differentiating $p^{-k-2}(p-1)/(p^k-1)$ in $\delta$ and using the preceding lower bound on $|p^k-1|$. Through $j\le M/2$ the cost is at most $C|\delta|(1+\log j)/M$. Beyond that it is at most $C|\delta|[(1+\log M)/M+1/(M-j)]$, which is $O(1+\log d_j)$ since $|\delta|\le d_j/100$ and $(1+\log t)/t$ decreases for $t\ge1$.

At $p_0$ the sum is
$$
 (1+O(1/M))\frac1M\sum_{k=K}^{j-1} g(k/M),\quad
 g(t)=\frac{2\pi i e^{-2\pi i t}}{e^{2\pi i t}-1}
     =\frac1t-\frac1{1-t}+h(t).
$$
Here $h$ extends smoothly to $[0,1]$. The singular contribution with the $1/M$ prefactor is
$H_{j-1}-H_{K-1}-H_{M-K}+H_{M-j}$, with $H_i$ harmonic numbers. This proves the claim, using $K\le L$ for $j>M/2$. The real part of $g$ is antisymmetric about $1/2$, and its imaginary part is $-\pi(1+2\cos(2\pi t))$. Thus $\int_0^1 h=-i\pi$. For bounded $\delta$, taking $K=L$ yields
$$
 S_{M-L}=-i\pi+O(1/L)+o_M(1)                                        \tag{12}
$$
by (11), the harmonic expression and Riemann summation.

For the nonlinear iteration put $R_j=p^{-j}(x_j-L_j)$. We have
$$
 R_j=R_K+c S_j+
 O\!\left(\sum_{k=K}^{j-1}\frac{1+\log d_k}{d_k^2}\right),
 \qquad |R_j|\le C_1(1+\log d_j).                                    \tag{13}
$$
To justify the bounds together, (5) gives $R_K=c\log K+D_++O((1+\log K)/K)+o_M(1)$ for fixed $K$. First choose $C_1$ large enough for $R_K+cS_j$ to satisfy half the indicated bound, using $d_j\ge K$. Up to a first failure of the bound on $R_j$, we have $|x_k|\ge c_0 d_k/2$ for sufficiently large $K$. By (4),
$$
 R_{k+1}-R_k=c p^{-k-2}/L_k+O((1+C_1)(1+\log d_k)/d_k^2).
$$
The summed remainder is at most $C(1+C_1)(1+\log K)/K$, excluding a first failure for sufficiently large $K$ and proving (13). The same argument excludes poles, including for complex parameters varying over compact sets. In (10) keep $K$ fixed, in (9) fix $K=L$ before sending $M$ to infinity.

Finally $L_{M-L}=-L+\delta/(2\pi i)+O((1+L)^2/M)$ by Taylor expansion of $(p^{M-L}-1)/(p-1)$. Since $p^{M-L}=1+O((1+L)/M)$, substitution of (12)–(13) proves (9) and (10).

# Existence and nearest-root distance

Use $M=m$ and consider $\delta$ in a fixed disk about
$$
 \delta_*=-2\pi^2 c-2\pi i(D_+-D_-).
$$
For fixed $L$, follow $L$ inverse steps from the target $y=rp$ using $1+rp(1-y^{-1/r})$ with the branch positive at positive arguments. This is analytic near $p=1$, and the resulting $x$ coordinate tends to $x_L^-$ uniformly on the disk. Subtract this backward coordinate from $x_{m-L}$. By (6) and (9) the analytic difference is
$$
 (\delta-\delta_*)/(2\pi i)+O((1+\log L)/L)+o_m(1).
$$
On any fixed small circle about $\delta_*$, take $L$ large, then $m$ sufficiently large for Rouché's theorem. There is a zero inside. At a zero the forward and backward coordinates agree, which implies (3) by composition on the sphere. Since the radius can be arbitrarily small, we can choose solutions with $\delta=\delta_*+o(1)$ as $m\to\infty$ (for example minimize distance to $\delta_*$ among the roots in a fixed parameter disk). Taking real parts and conjugating gives (1).

By (7), for every fixed $\epsilon>0$ the region $m|s|\le2\pi-\epsilon$ has no roots for large $m$, since $x_m$ is large and $X_*(p)$ bounded. Together with the constructed roots and $|q-(1-r)|=r|e^s-1|$ this proves the distance assertion.

# All roots at this scale

Take any root sequence as in Theorem 2 and conjugate if necessary to have $\operatorname{Im}s\ge0$. By (7), $\liminf m\operatorname{Im}s\ge2\pi$. In particular $\operatorname{Im}s>0$ eventually. We must have $m\operatorname{Re}s\to0$, since on a subsequence with $|m\operatorname{Re}s|$ bounded below the proof of (7) works up to $m$. Indeed after passing to a limit of $ms$ with nonzero real part the entire segment $[0,ms]$ stays uniformly away from the nonzero multiples of $2\pi i$.

Let $M$ be the nearest integer to $2\pi/\operatorname{Im}s$ and write $\delta=M^2(s-2\pi i/M)$. Then
$$
 |\operatorname{Im}\delta|=O(1),\qquad |\delta|=o(M),\qquad
 \liminf m/M\ge1,\quad m/M\le2-\epsilon
$$
eventually for some fixed $\epsilon>0$. If $m\le M-L$ in the range of (13), $|x_m|\ge c_0d_m/2$ excludes a root for sufficiently large $L$, since $X_*(p)$ is bounded.

First suppose $|\delta|\to\infty$ on a subsequence. With $L=\lceil100|\delta|\rceil$ the estimate (10) gives
$$
 x_{M-L}=-L+\delta/(2\pi i)+o(L).
$$
Its imaginary part has magnitude asymptotic to $L/(200\pi)$. For the next $2L$ steps, uniformly in $0\le h\le2L$,
$$
 x_{M-L+h}=x_{M-L}+h+o(L).
$$
Indeed, while the imaginary part exceeds $L/(400\pi)$ in magnitude and $|x|\le4L$, each step differs from addition of one by $O(L/M+1/L)$ by (4). Summing excludes a first exit from these bounds. No such point can equal the target. At $M+L$ the real part is asymptotic to $L$, dominating the imaginary part in magnitude. A restart by (8) excludes the remaining times up to $m$. This contradiction shows $\delta$ is bounded. Since $m/M$ stays bounded, this proves the $O(m^{-2})$ conclusion for every fixed $r$.

Now pass to a subsequence with $\delta\to d$. We shall prove
$$
 \left|\frac{\operatorname{Re}d}{2\pi}+\pi c\right|
 \le 0.99\pi c ,                                                      \tag{14}
$$
with left side zero for $r=2$. This proves (2) since $M\operatorname{Im}s\to2\pi$.

## The limiting orbit

By taking $L$ large and fixed in (9) and (13), $m-M$ is bounded below. Pass to a subsequence with $m-M$ converging to an integer $b$ or to $+\infty$. Take a diagonal subsequence on the sphere so that $y_{M+j}\to Y_j$ for all fixed integers $j\le b$ (all integers if $b=+\infty$). The limiting orbit satisfies $Y_{j+1}=f_1(Y_j)$ and, for finite $b$, $Y_b=r$. By (9),
$$
 X_{-L}:=\frac{1}{a(1-Y_{-L})}
   =-L+c\log L+D_++d/(2\pi i)-i\pi c+O((1+\log L)/L) .                 \tag{15}
$$
In particular $Y_{-L}\to1$ through values different from one.

Every $Y_j$ is finite and has real part at least one. Indeed $f_1(\infty)=0$, and $f_1$ maps $\{\operatorname{Re}y<1\}$ into the open unit disk. Entering this half-plane is impossible if the terminal value $r$ is reached. If $b=+\infty$, every orbit entering that half-plane tends to one. In the disk, Schwarz–Pick bounds its hyperbolic distance to the orbit of zero, which tends to one by (5). In $x$ coordinates this gives $|x|\to\infty$, then $x_j/j\to1$ by (4). By continuity, at a fixed index the actual trajectory then has a sufficiently large positive real part dominating the imaginary part for (8) to apply. The remaining time is below $(1-\epsilon/2)M$. This restart prevents the actual orbit from ending at $X_*(p)$, a contradiction.

For binary trees a nonreal $Y_j$ is also impossible. In this case $f_1(y)=(2/(3-y))^2$ preserves the slit sphere $\widehat{\mathbb C}\setminus[1,\infty]$, since every preimage of that ray lies in $[1,5]$. The slit sphere maps conformally to a half-plane by $\sqrt{1-y}$ with positive real part. The same Schwarz–Pick and restart argument applies there. Thus (15) has imaginary part tending to zero, proving the stronger binary claim.

# Controlling the nonreal inverse branches for $r\ge3$

Write $\alpha=1/r$ and use $z=1/(y-1)=-a x$. The principal inverse branch $y\mapsto1+r(1-y^{-1/r})$ of $f_1$ corresponds to
$$
 P_\alpha(z)=\frac{\alpha}{1-(z/(1+z))^\alpha}.
$$
Take the principal logarithm. All steps sufficiently far back in (15) use the principal branch since the only inverse branch fixing one is the principal one. If **every** backward step is principal and $b$ is finite, all the $Y_j$ are real, as required. If $b=+\infty$, an all-principal orbit would be impossible. Indeed it could never hit one, since its entire past would have to be one. On the closed right half-plane away from zero we have $\operatorname{Re} P_\alpha(z)\ge\operatorname{Re} z+\alpha/2$ as proved below, precluding arbitrarily long forward runs of principal steps from a fixed $z$.

Otherwise take the nonprincipal backward step with earliest predecessor index. The $z$ value of this predecessor is
$$
 z_0=\frac{\alpha}{1-t e^{i\theta}},\qquad
 0<t\le1,\qquad 3\pi/(2r)\le|\theta|\le\pi .
$$
Indeed the image has real part at least one, so its argument is at most $\pi/2$ in magnitude and its modulus is at least one. Every nonprincipal inverse root differs by a nonzero multiple of $2\pi/r$ in argument. Thus
$$
 \operatorname{Re}z_0\ge\alpha/2,\qquad
 |\operatorname{Im}z_0|\le(\alpha/2)\cot(3\pi/(4r))
 \le2/(3\pi)<0.213 .                                                 \tag{16}
$$
For the imaginary part maximize $t|\sin\theta|/(1-2t\cos\theta+t^2)$ at $t=1$. All earlier values are principal iterates of $z_0$. We show
$$
 \limsup_{j\to\infty}|\operatorname{Im}P_\alpha^j(z_0)|
 \le0.99\pi(1-\alpha)/6.                                             \tag{17}
$$
Since $ac=(1-\alpha)/6$, this proves (14) by (15).

## Comparison with the logarithmic mean

By conjugation we may take $z$ in the closed first quadrant away from zero. Define
$$
 P(z)=\frac1{\log(1+1/z)}=\int_0^1 z^t(z+1)^{1-t}\,dt .
$$
The maps $P_\alpha,P$ preserve this quadrant and satisfy
$$
 \operatorname{Re}P_\alpha(z)\ge\alpha/2+\operatorname{Re}P(z)
 \ge\alpha/2+\operatorname{Re}z,\qquad
 0\le\operatorname{Im}P_\alpha(z)\le\operatorname{Im}P(z).
$$
The second real-part inequality follows from the integral since $|z+1|\ge|z|$ and $\arg(z+1)\le\arg z$. For the others put $u=(\alpha/2)\log(1+1/z)=X-iY$, so $X>0$, $0\le Y<\pi/2$. We have $P_\alpha=\alpha(1+\coth u)/2$ and $P=\alpha/(2u)$. The real and imaginary parts of $\coth u$ are respectively $\sinh(2X)$ and $\sin(2Y)$ divided by $2(\sinh^2 X+\sin^2 Y)$. Comparing with $1/u$ gives the bounds, using
$$
 \frac{\sinh(2X)}{2X}\ge\left(\frac{\sinh X}{X}\right)^2\ge1,\qquad
 0\le\frac{\sin(2Y)}{2Y}\le\left(\frac{\sin Y}{Y}\right)^2\le1
$$
with continuous values at zero.

For every $j\ge0$, $\operatorname{Im}P^j(z)$ decreases weakly with the real part and increases weakly with the imaginary part. Indeed write $\theta=\arg z,\ \phi=\arg(z+1),\ \theta'=\arg P(z)$. Pair $t$ and $1-t$ in the integral. The smaller angle has at least as much weight by the modulus ordering, so $\phi\le\theta'\le(\theta+\phi)/2$. Consequently
$$
 -(\theta-\theta')\le\arg P'(z)=2\theta'-\theta-\phi\le0 .
$$
The lower bounds telescope under iteration and sum to at least $-\pi/2$, placing every iterate derivative in the fourth quadrant. This gives both monotonicities, and real parts increase in both coordinates. In particular applying $\operatorname{Im}P^j$ to the preceding one-step comparison gives
$\operatorname{Im}P^j(P_\alpha(z))\le\operatorname{Im}P^{j+1}(z)$. Repeating bounds the imaginary part in (17) by that of $P^j$ at the appropriate corner of (16).

## Three finite bounds and the tail

The needed inequalities are given below. The initial imaginary part is always $213/1000$. Decimals are rational bounds.

|$r$|Initial real part|Lower bound for $\operatorname{Re}P^8$|Upper bound for $\operatorname{Im}P^8$|
|:---|---:|---:|---:|
|3|$1/6$|3.75|0.322|
|4,5|$1/10$|3.66|0.348|
|$\ge6$|0|3.54|0.402|

For exact reproduction see **corners.py**. At a rational point write $1+1/z=A-iB$ and evaluate the logarithm via $\operatorname{atanh}v-i\arctan(B/A)$ for $v=(A^2+B^2-1)/(A^2+B^2+1)$. Take 192 terms of the atanh series and bound the tail by $v^{385}/[385(1-v^2)]$. For arctan use 48 terms with alternating remainder, reducing arguments above $1/2$ by subtracting $\pi/4$ and using Machin's identity for $\pi$. Enclose each rectangular image by the proved coordinate monotonicities and round outward to multiples of $10^{-9}$ at each step.

For $x=\operatorname{Re}z>0$, differentiating the integral twice gives $|P''(z)|\le1/(6x^3)$ since the integrand acquires the factor $-t(1-t)/(z^2(z+1)^2)$. Integrating along the horizontal ray to infinity, using $P(z)=z+1/2+O(1/z)$ there, yields
$$
 |P'(z)-1|\le1/(12x^2),\qquad |P(z)-z-1/2|\le1/(12x).
$$
After eight steps $x\ge7/2$. Each further step increases the real part by at least $9/20$ and multiplies the imaginary part by at most $1+1/(12x^2)$ by integration along a vertical segment. The total remaining factor is at most
$$
 \exp\!\left[\frac1{12}\left(\frac4{49}+\frac{40}{63}\right)\right]<1.064
$$
by comparing the sum with an integral. Multiplying the last column by $1.064$ gives strictly less than $0.99\pi(r-1)/(6r)$ in each row. This proves (17) and completes Theorem 2.

# References

1. G. F. Royle and A. D. Sokal, [Linear bound in terms of maxmaxflow for the chromatic roots of series-parallel graphs](https://arxiv.org/abs/1307.1721), Appendix B.
2. D. Titov, [Physics Commons submission 8684](https://github.com/OpenRSI-Foundation/physics-commons/issues/8684), [An additive 1/10 bound for complete leaf-joined trees](https://github.com/DTitovAI/physics-commons-research/blob/75ad13d9a3037b210b6e58b32f55b2507ea1d4e8/pc-12291-puncture-bound/proof.md).
