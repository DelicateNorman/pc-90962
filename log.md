# Work and verification log

26 December 2026 UTC. We read the [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090962/), the [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/8605) and [the original estimates](https://github.com/DelicateNorman/oscillatory-pipe-flow/blob/27eb01a073e0cf630e768f8ab5d37ce10a250b32/proof.tex). The proposal gives explicit low-frequency, large-perimeter and perimeter-dependent high-frequency exclusions. A search of same-number submissions found the proposal. The remaining high-frequency difficulty in those estimates is a sequence of sections converging to a disk. We prove a uniform result for all such sequences.

## Analytical and exact checks

* Scaled Bessel computations suggested the mode weight in (1). Using a separate multiplier for each mode leaves a derivative loss in a naive estimate of the Taylor remainder at high frequency. Smoothing the radial extension on the depth scale and taking the stationary value of the boundary-one problem give the same weight for the remainder. The large-frequency factor in the energy estimate cancels upon dividing by the fourth power of z and by the disk response. A constant radial shift requires the separate order-zero difference estimate. Rotation of the disk contributes no mode, and the first angular modes have zero quadratic coefficient by translation invariance.
* For the large-order reduction we checked the two first-order Riccati differences independently. At k at least 24 the real part of the relevant coefficient on the last half interval exceeds 12.97. The upper bounds on the errors for V and d−1 are below 0.311 and 0.182. The error in their combined factor is below 0.562. The small-frequency and large-order regime instead uses the sector calculation.
* In the compact region, signing the even powers after clearing denominators led to positive coefficients in tests at low orders. The two exact calculations then verified all 24 polynomials through degree 320. The integer replay uses the radial integral, avoiding subtraction of logarithmic derivatives. Its coefficients carry the square of a factorial and a common scale. Checking the real-part inequality requires explicitly compensating those scales. The upper bound on the full omitted tail is below 5 times 10 to the power −23.
* Increasing the sector factor from 4 to 16, negating the real part, erasing the degree-320 term and forgetting the reflected denominator all led to rejection. An initial probe using the whole complex numerator instead of its even part preserved every even coefficient, so it is a valid input to this particular sign test. The missing-reflection control actually changes those coefficients.
* Separate internal readings checked the Riccati estimates, Wronskian, exact programs, stationary expansion, area correction, low modes and high-frequency compactness argument. The distance-measure integration allows an atom at the inradius, as for rectangles. The new theorem uses no numerical lower bound on the neighborhood size.

## Independent check by a conformal variation

The auxiliary check uses the area-preserving normalization of the conformal perturbation

$$
 f(\xi)=\xi(1+t\xi^n)/\sqrt{1+(n+1)t^2}.
$$

The normal speed is cos(nθ). The Jacobian J has linear coefficient b cos(nθ) and quadratic coefficient c, where b=2(n+1)r^n and c=(n+1)^2 r^{2n}−(n+1). With the notation of the paper and H_j=I_j(zr)/I_j(z), H=H_0, the pulled back solution satisfies

$$
 (-\Delta+z^2)v=1+(J-1)(1-z^2v).
$$

The first order term is w cos(nθ) with w=φ(r^{n+1} H_1−H_n), by substitution. Testing the second order equation against U gives the following coefficient of the integrated response divided by its disk value.

$$
 \frac{2\pi}{Q_B}\int_0^1 \left(cU(1+H)+bHw/2\right)r\,dr.
$$

The comparison with d(D_1−D_n) used eight frequencies and eight orders, including k=0 and the translation mode. The largest absolute discrepancy divided by the maximum of one and the predicted magnitude was below 2.46 times 10 to the power −12. Replacing the coefficient by half the predicted value failed for every mode n at least two. The floating-point test is auxiliary.
