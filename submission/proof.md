---
title: "A frequency-uniform neighborhood of the disk for oscillatory pipe flow"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90962"
---

# Theorems

For a bounded plane domain of area $\pi$ let $u\in H^1_0(\Omega;\mathbb C)$ solve
$$
 (-\Delta+i k^2)u=1,\qquad Q_\Omega=\int_\Omega u,\qquad k=\sqrt\omega\ge0.
$$
Let $B$ be the unit disk. We address [PC-90962](https://openrsi.foundation/openrsi-physics/commons/p/PC-090962/). The proposal [1] gives a large-frequency comparison for convex domains when $k(P/(2\pi)-1)\ge18$, with $P$ the perimeter. This condition by itself gives no common frequency threshold as the domain approaches the disk.

**Theorem 1.** There are absolute constants $\varepsilon>0$ and $k_*<\infty$ such that every bounded open convex $\Omega$ of area $\pi$ other than a translated disk satisfies
$$
                  |Q_\Omega|<|Q_B|
   \quad\text{if}\quad P/(2\pi)<1+\varepsilon\quad\text{or}\quad k\ge k_* .
$$
The first assertion holds at **all** frequencies. The second is uniform over **all** convex sections. The thresholds here are existential. We do not resolve the comparison for the remaining domains and frequencies.

Here is a quantitative local version which does not require convexity. Use polar coordinates centered at the centroid, write the boundary as $1+g(\theta)$ with the domain inside this radial graph, and put $g_j=(2\pi)^{-1}\int_0^{2\pi}g(\theta)e^{-ij\theta}\,d\theta$.

**Theorem 2.** There exist absolute $c,C,\tau_0>0$ such that if $\tau=\|g\|_{W^{1,\infty}}\le\tau_0$ and the area is $\pi$, then for all $k\ge0$
$$
 c\sum_{|j|\ge2}\frac{j^2}{|j|+k}|g_j|^2
 \ \le\ 1-\frac{|Q_\Omega|}{|Q_B|}
 \ \le\ C\sum_{|j|\ge2}\frac{j^2}{|j|+k}|g_j|^2 .                         \tag{1}
$$

Two points are important for uniformity. The multiplier of each mode of order at least two has a strictly positive real part after normalization by the **complex** disk response. We verify this by differential inequalities and a finite rational coefficient test. Also, the remainder in the shape expansion must have the same change of scale at $|j|\sim k$ as the quadratic part. We obtain it using a boundary extension smoothed at a scale proportional to depth.

# Disk multipliers

Use $z=e^{i\pi/4}k$. Put
$$
 F_n(X)=\sum_{j\ge0}\frac{n!X^j}{j!(n+j)!},\qquad
 I_n(z)=\frac{(z/2)^n}{n!}F_n(z^2/4),\qquad D_n(k)=\frac{zI_n'(z)}{I_n(z)} .
$$
We use continuous limits at zero. The regular solution of $(-\Delta+z^2)v=0$ with boundary datum $e^{in\theta}$ is $I_n(zr)e^{in\theta}/I_n(z)$ for $n\ge0$, as follows by the series. The denominator cannot vanish at positive $k$ by Dirichlet uniqueness. The outward derivative multiplier for either sign of the mode is $D_n$. Integrating against the conjugate solution gives $2\pi\Re D_n$ equal to its Dirichlet energy, which is at least the energy $2\pi n$ of the harmonic extension.

The disk solution $U=(1-I_0(zr)/I_0(z))/z^2$ satisfies
$$
 \phi=U'(1)=-\frac{I_1(z)}{zI_0(z)},\qquad
 Q_B=\frac{\pi I_2(z)}{z^2 I_0(z)},\qquad
 d(k)=\frac{\pi\phi^2}{Q_B}=\frac{I_1(z)^2}{I_0(z)I_2(z)}
       =\frac{2+D_2(k)}{1+D_1(k)} .                                      \tag{2}
$$
These identities follow by integrating the series and using $n+D_n=zI_{n-1}/I_n$ for $n\ge1$. In particular $Q_B\ne0$, including $Q_B(0)=\pi/8$.

**Multiplier lemma.** Uniformly for integers $n\ge2$ and $k\ge0$,
$$
 c\frac{n^2}{n+k}\le\Re[d(D_n-D_1)]
 \le |d(D_n-D_1)|\le C\frac{n^2}{n+k}.                                 \tag{3}
$$

## Large frequencies and large orders

Write $W_n=\sqrt{n^2+ik^2}$ with nonnegative real part. The series gives the Riccati equation $kD_n'=W_n^2-D_n^2$. For $E_n=D_n-W_n$ this gives
$$
 kE_n'=-(D_n+W_n)E_n-kW_n',\qquad
 |kW_n'|\le |W_n|\le\sqrt2\,\Re W_n.
$$
Hence $|E_n|\le\sqrt2$ for every $n\ge0$, by the integrating factor and $E_n(0)=0$. Indeed the modulus of the evolution kernel from $t$ to $k$ is at most $\exp(-\int_t^k \Re W_n(s)\,ds/s)$, whose derivative in $t$ times $\sqrt2$ dominates the kernel modulus times $|W_n^{\prime}(t)|$.

For $n\ge2$ put $A=W_n+W_1$, $V=(D_n-D_1)A/(n^2-1)-1$. We have
$$
 kV'=-(D_n+D_1-kA'/A)V+kA'/A-E_n-E_1,
 \qquad kA'/A=ik^2/(W_n W_1).
$$
The forcing has modulus less than 4, and the real part of the coefficient of $-V$ is at least $n$ and at least $\sqrt2 k-4$. Since $V(0)=0$, integration first gives $|V|\le4/n$. For $k\ge24$, on $[k/2,k]$ the real part is greater than $12.9$, giving
$$
 |V(k)|\le 2\cdot2^{-12.9}+4/12.9 < 0.312 .
$$
Here $|d-1|\le (1+2\sqrt2+3/|W_2+W_1|)/(k-1-\sqrt2)<0.19$ by (2). Thus $|d(1+V)-1|<0.57$. Since $0\le\arg A\le\pi/4$ and $|A|$ is comparable to $n+k$, this gives (3).

For $0\le k\le24$ we will check
$$
             \Re d>1/2,\qquad |\Im d|<\tfrac12\Re d .                   \tag{4}
$$
If $n\ge24$, $|V|\le1/6$ then gives
$$
 \Re[d(1+V)e^{-i\arg A}]
 \ge (1/(2\sqrt2)-\sqrt5/12)\Re d>0.
$$
This proves the required lower estimate. The upper follows by boundedness of $d$ on the compact interval.

## A finite coefficient calculation

Use $X=ik^2/4$, with $|X|\le144$, and write $a=F_0(X), b=F_1(X), c_2=F_2(X), f=F_n(X)$. A superscript $-$ denotes substitution of $-X$, which gives complex conjugation on this segment. Define
$$
 P=2 b^2(a c_2)^-,\quad E=(P+P^-)/2,\quad O=(P-P^-)/2 .
$$
We test the real parts of the following entire functions.
$$
 \begin{aligned}
 &E-(a c_2)(a c_2)^-/2,\
 &E^2+4O^2,\\
 &2b\big[(n-1)bf+2X(bf'-fb')\big](a c_2 f)^-\qquad (2\le n\le23).
 \end{aligned}                                                         \tag{5}
$$
Here the primes are in $X$. Positivity of the real parts in the first two tests proves (4), since $d=P/|a c_2|^2$ and $O$ is pure imaginary. In the last test the expression equals $|a c_2 f|^2 d(D_n-D_1)$. Strict positivity of the real part gives (3) for the finitely many remaining orders by compactness.

For each expression $G$ in (5), the 161 rational numbers
$$
                   (-1)^j [X^{2j}]G,\qquad 0\le j\le160
$$
are all positive, with the constant term at least one. The exact finite calculation is specified below. Odd powers contribute zero to the real part. On $|X|=576$ every $F_n$ and $F_n'=F_{n+1}/(n+1)$ have modulus at most $e^{48}$ by comparison with $(\sum_{j\ge0}24^j/j!)^2$. Thus $|G|\le10^4 e^{384}$. Cauchy's estimate bounds the entire omitted tail on $|X|\le144$ by $10^4 e^{384}4^{-321}/(1-1/4)<1/2$. This proves strict positivity and finishes the lemma.

**Reproduction of (5).** The program **coeffs.py** uses ordinary rational polynomials truncated at input degree 320, starting at 1 and dividing the previous coefficient by $j(n+j)$ at degree $j$. It forms (5) exactly and checks every signed even coefficient. Differentiation is always accompanied by $X$, so the input degrees suffice.

The independent **replay.py** uses integer arrays proportional by a positive constant to $(j!)^2[X^j]F_n=1/\binom{n+j}{n}$. It multiplies arrays by convolution with weights $\binom{j}{i}^2$ at output index $j$. In the first test it compensates for the separate integer scales using the constant entries. In the second it uses the even coefficients of $5P^2-3PP^-$, twice those of the second test. In the last tests it replaces the square bracket by the series with coefficients
$$
           \frac{n^2-1}{n+1+2j}[X^j](bf).
$$
Indeed the radial equations give $(D_n-D_1)/(n^2-1)=\int_0^1 r^n F_n(Xr^2)F_1(Xr^2)\,dr/(bf)$ by subtracting the cross products and integrating the radial Wronskian. The replay drops common positive factors. Both computations verify all 3,864 signs.

# A uniform expansion for radial graphs

Here we allow the area to vary. Set
$$
 \mathcal W=\sum_{j\in\mathbb Z}\frac{1+j^2}{1+|j|+k}|g_j|^2 .
$$
We will show that the terms through degree two in $g$ of $Q_\Omega/Q_B$ have a remainder bounded by $C\tau\mathcal W$, uniformly in $k$. First we estimate the remainder without needing the explicit derivatives.

## Extension and pullback

Choose a smooth even compactly supported real kernel $\psi$ on the line of integral one. For $1/2<r\le1$ choose a smooth cutoff $\chi$ equal to one near one and zero near $1/2$. Set
$$
 V(r,\theta)=e_r\chi(r)\int_{\mathbb R}\psi(s)g(\theta-(1-r)s)\,ds,
$$
and set $V=0$ in the inner disk. Here $e_r$ is the radial unit vector. The map $x\mapsto x+V(x)$ is bi-Lipschitz onto the graph domain for small $\tau$, since it preserves rays, takes the correct boundary values and $\|DV\|_\infty\le C\tau$. Put $b=|DV|$ in this section. For any fixed $\alpha>0$,
$$
             \int_B b^2 e^{-\alpha k(1-r)}\le C_\alpha\mathcal W.         \tag{6}
$$
Indeed the scalar extension multiplier is $\chi(r)\widehat\psi(j(1-r))$. It and its first spatial derivatives are bounded in modulus by $C(1+|j|)(1+|j|(1-r))^{-2}$, by integration by parts. The angular derivative of $e_r$ is bounded. Parseval and radial integration give (6), using the smaller of the decay lengths $1/(1+k)$ and $1/(1+|j|)$.

Write $J=\det(I+DV)$, $G=J(I+DV)^{-1}(I+DV)^{-T}$. After pullback use the symmetric complex **bilinear** form
$$
 a_g(v,w)=\int_B \nabla v\cdot G\nabla w+z^2 Jvw .
$$
The notation $a_0$ denotes its value on the undeformed disk. In the expansions of $G,J$ the degree $j=1,2$ terms are bounded pointwise by $Cb^j$ and the remainder by $Cb^3$ by Taylor's formula. These are expansions in $DV$.

For $k\ge1$ write $v=1-z^2 u$ in physical coordinates. It solves the homogeneous equation with boundary value one. Using the same letter after pullback, $a_g(v,w)=0$ for every zero-trace $w$. Thus the stationary value of $a_g(v,v)$ with boundary one is $a_g(v,1)=z^2\int_\Omega(1-z^2u)$. In particular
$$
                         Q_\Omega=|\Omega|/z^2-a_g(v,v)/z^4 .            \tag{7}
$$
For $0\le k\le1$ we use the zero-boundary formulation directly. The stationary value of $a_g(v,v)-2\int_B Jv$ on zero-trace functions equals $-Q_\Omega$ at the pulled back $v=u$.

## Estimating the remainder

In either case write the functional as $a_g(v,v)-2l_g(v)$, with $l_g=0$ for the boundary-one problem. Let $v_0$ denote the undeformed solution, $w=v-v_0$ and $K=\max(1,k)$. On zero-trace functions use the norm
$$
              \|w\|_*^2=\int_B |\nabla w|^2+K^2|w|^2 .
$$
The forms are uniformly bounded in this norm and invertible on the zero-trace space with uniform inverse bound. This follows by testing against the conjugate and taking the real part after rotation by $e^{-i\pi/4}$, using Poincaré for $k\le1$. The form difference has norm at most $C\tau$.

For $k\ge1$ on the support of the deformation,
$$
          |v_0|+|\nabla v_0|/k\le C e^{-k(1-r)/\sqrt2}.
$$
Indeed $v_0=I_0(zr)/I_0(z)$. Integrate the real logarithmic derivative $\Re D_0(kr)/r$ from $r$ to one, using $|D_0(s)-W_0(s)|\le\sqrt2$ and $r\ge1/2$. For $k\le1$ the disk solution $U$ and its gradient are bounded by compactness and the series at zero.

Let $R_g=l_g-l_0-(a_g-a_0)(v_0,\cdot)$ on zero-trace functions and $R_1$ its linear part. From (6), Cauchy–Schwarz and the preceding estimates,
$$
       \|R_g\|_{*'}\le CK\sqrt{\mathcal W},\qquad
       \|R_g-R_1\|_{*'}\le C\tau K\sqrt{\mathcal W}.
$$
For example, a first-order coefficient against $v_0$ is bounded using the $L^2$ norm of $b(|\nabla v_0|+K|v_0|)$, and the loading term at small $k$ uses $\|b\|_2$. Define $w_1$ by $a_0(w_1,\cdot)=R_1$. Since $a_g(w,\cdot)=R_g$, subtraction and the inverse bound give
$$
 \|w\|_*+\|w_1\|_*\le CK\sqrt{\mathcal W},\qquad
 \|w-w_1\|_*\le C\tau K\sqrt{\mathcal W}.
$$
The stationary value is exactly
$$
         a_g(v_0,v_0)-2l_g(v_0)-a_g(w,w).
$$
Replacing the last form by $a_0(w_1,w_1)$ costs at most $C\tau K^2\mathcal W$. Truncating the first terms through degree two costs at most the same, by the $Cb^3$ remainder, (6) and the bounds for $v_0$. In (7) the area is exactly quadratic. Finally $|Q_B|\ge c/K^2$ by (2), continuity and $z^2Q_B/\pi=1-2D_0(k)/z^2\to1$. Using (7) when $k\ge1$ proves the claimed normalized remainder for both ranges.

## Identification of the derivatives

First let $g$ be a trigonometric polynomial and replace it by $t g$. In physical coordinates use $U+t v_1+t^2v_2$, where $v_1,v_2$ solve the homogeneous equation with data on the unit circle
$$
       v_1=-\phi g,\qquad v_2=-g\partial_r v_1-U''(1)g^2/2 .
$$
These finite sums of regular modes extend smoothly beyond the disk, and the trace on the moving boundary is $O(t^3)$ for fixed $g,k$. The error in the integrated solution is $O(t^3)$ since the squared modulus of a homogeneous solution is subharmonic. Green's identity gives $\int_B v_i=-\phi\int_{\partial B}v_i$. Expanding the upper limit of radial integration, the first two coefficients of $Q$ are
$$
     \phi^2\int g,\qquad
     \phi\int g\partial_r v_1+\tfrac12(\phi U''(1)-\phi)\int g^2 ,
$$
where the integrals on the right are over the circle. We used the moving-strip contribution $\int(gv_1+\phi g^2/2)$. The radial equation gives $U''(1)=-1-\phi$, and differentiation in a Cartesian direction gives $U''(1)=\phi D_1$.

Since $\partial_r v_1$ has Fourier coefficients $-\phi D_{|j|}g_j$, division by $Q_B$ yields
$$
 \frac{Q_\Omega}{Q_B}
   =1+\frac{\phi^2}{Q_B}(|\Omega|-\pi)
      -2\sum_{j\in\mathbb Z} d(D_{|j|}-D_1)|g_j|^2
      +O(\tau\mathcal W).                                              \tag{8}
$$
The coefficients agree with those in the pullback expansion by uniqueness of the Taylor coefficients along each line $tg$. For Lipschitz $g$ take Fejér means. They converge uniformly and in $H^1$ with no increase in the Lipschitz norm. The extension derivatives converge in $L^2$ by (6) at $k=0$, with a common uniform bound. The solutions converge in the energy norm for fixed $k$ by subtracting the pulled back equations, since the bounded coefficient differences tend to zero in measure and multiply a fixed $L^2$ function on the right. The series in (8) converge by (3) and the $H^1$ convergence. This proves (8) in the stated regularity.

# The area and centroid constraints

We first record $|d(D_0-D_1)|\le C/(1+k)$. Indeed $d$ is bounded, and $\Delta=D_0-D_1$ is bounded by the estimates for $E_n$ and $W_n$. It satisfies $k\Delta'=-1-(D_0+D_1)\Delta$. On $[k/2,k]$ the real part of the coefficient $D_0+D_1$ is at least $k/\sqrt2-2\sqrt2$. For large $k$ integrating from $k/2$ gives the claimed decay.

Let $S=\sum_j |g_j|^2$. Area and centroid give
$$
  \int(2g+g^2)=0,\qquad \int e^{i\theta}(1+g)^3=0.
$$
Thus $|g_0|+|g_1|+|g_{-1}|\le CS$ and the low-mode part of $\mathcal W$ is at most $CS^2/(1+k)\le C\tau^2\mathcal W$, since $\mathcal W\ge cS/(1+k)$. The zeroth mode of the sum in (8) satisfies the same error bound, and the first modes vanish. The rest of $\mathcal W$ is comparable to the sum in (1). Equations (3) and (8) imply that $Z=1-Q_\Omega/Q_B$ satisfies
$$
           \Re Z\ge c\mathcal W,\qquad |Z|\le C\mathcal W
$$
for sufficiently small $\tau$. Since $\mathcal W\le C\tau^2$, using $1-|1-Z|^2=2\Re Z-|Z|^2$ proves Theorem 2.

# Convex sections

As $P\to2\pi$, convex sections of area $\pi$ centered at their centroids converge in Hausdorff distance of closures to the closed disk. Indeed the diameter is at most $P/2$, so by compactness of convex bodies every sequence with this perimeter limit has a convergent subsequence. Area and centroid pass to the limit by convergence of indicators off the boundary (a lower-dimensional limit would have zero area), and perimeter passes by the width formula. The isoperimetric equality case identifies the limit. Equivalently the sections lie between disks of radii $1-\eta$ and $1+\eta$ with $\eta\to0$, using support functions. The radial function $R$ is Lipschitz since $1/R$ is the support function of the polar body. At differentiability points a supporting line has distance
$$
                  R/\sqrt{1+(R'/R)^2}\ge1-\eta
$$
from zero. Hence $\|R-1\|_{W^{1,\infty}}\to0$. Theorem 2 proves the first part of Theorem 1.

For completeness we give the short high-frequency argument needed for the second part, using distance estimates from [1, Sections 3, 4 and 7]. Write $p=P/(2\pi)$, $d_\Omega$ for interior distance to the boundary, $\rho=\max d_\Omega$ and $P(t)$ for the perimeter of $\{d_\Omega>t\}$, zero once empty. By coarea, monotonicity and homothety toward an incenter,
$$
 \pi=\int_0^\rho P(t)\,dt,\qquad P(1-t/\rho)\le P(t)\le P
             \quad(0<t<\rho),\qquad 1/(2p)\le\rho\le1/p.
$$
Set $F=z^2Q_\Omega/\pi$. With probability weights $(\int\varphi_j)^2/\pi$ on an orthonormal real Dirichlet eigenbasis and $U=k^2/\lambda_j$, Cauchy–Schwarz gives
$$
 1-|F|^2\ge\mathbb E(1+U^2)^{-1}\ge\mathbb E(1+U)^{-2}
     =\pi^{-1}\int_\Omega v^2,
$$
where $(-\Delta+k^2)v=0$ with boundary one. Indeed $v=1-k^2(-\Delta_D+k^2)^{-1}1$. For each supporting line the exponential of $-k$ times the distance to that line is a solution bounded by one on the boundary. Comparing and using a closest supporting line gives $v\ge e^{-k d_\Omega}$. Integrating in the collar of depth $\min(\rho/2,1/k)$ now gives
$$
                     1-|F|^2\ge c\min(1,p/k).                           \tag{9}
$$
For the disk $F_B=1-2D_0/z^2=1-2/z+O(k^{-2})$ as $k\to\infty$. Any sequence with $|F|\ge |F_B|$ and $k\to\infty$ must therefore have $p$ bounded.

For such a sequence we need one more term of information. Let $w=1-z^2u$, $e=\exp(-z d_\Omega)$ and $\mu=-\Delta d_\Omega$, a positive measure by concavity. Then
$$
                     \int_\Omega w= P/z-z^{-1}\int_\Omega we\,d\mu.       \tag{10}
$$
To check this, the pushforward of $\mu$ by $d_\Omega$ on $(0,\infty)$ is $-dP(t)$ in the Stieltjes sense, since testing against a compactly supported smooth function of distance gives $\int\psi(d_\Omega)\,d\mu=\int\psi'(t)P(t)\,dt$. Thus $\mu$ has total mass $P$ and $\int e=(P-\int e\,d\mu)/z$. Also $(-\Delta+z^2)e=-ze\mu$ weakly. Pairing the equation for $w-e$ with $u$ gives $\int(w-e)=z\int ue\,d\mu$, proving (10). These identities use $|\nabla d_\Omega|=1$ almost everywhere. The distance tests follow by interior smoothing. For testing with $u$, note $|w|\le1$ by subharmonicity of the squared modulus (or the weak maximum principle applied by truncation). The Poisson equation then gives continuity of $u$ up to the boundary on a convex domain. Extending by zero, shrinking toward an interior point and mollifying gives smooth compactly supported tests converging uniformly and in $H^1_0$.

Since $\mu\{d_\Omega\le t\}=P-P(t)\le Pt/\rho$, integration against the decaying exponential bounds $\int |e|\,d\mu\le \sqrt2 P/(k\rho)$. Thus (10) gives $F=1-2p/z+O(p^2/k^2)$, uniformly. For bounded $p$ this implies $|F|=1-\sqrt2 p/k+O(k^{-2})$. Comparison with the disk forces $p\to1$. The first part of Theorem 1 rules this out for a sequence of nondisks. This completes the proof.

# Reference

1. X. Zhang and Z. Cui, [Physics Commons proposal 8605](https://github.com/OpenRSI-Foundation/physics-commons/issues/8605), [Does a circular pipe maximize oscillatory flow amplitude?](https://github.com/DelicateNorman/oscillatory-pipe-flow/blob/27eb01a073e0cf630e768f8ab5d37ce10a250b32/proof.tex).
