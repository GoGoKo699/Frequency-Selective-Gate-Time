# Selective flip with a first-order gain constraint

Keep the [shared-drive model](result.md) with positive fixed spacing Δ, amplitude cap A and variation at most LT for fixed positive L. Require the resonant propagator to equal $`-iX`$ and have zero derivative at zero under $`u\mapsto(1+g)u`$. At nominal gain the joint channel must have half-diamond error at most $`0\lt\epsilon\lt1`$ relative to the flip and free spectator evolution. No individual phase updates are supplied.

Write $`\delta=\arcsin\epsilon`$. Then

```math
\lim_{N\to\infty}\frac{T_N}{\ln N}=
\frac{\ell^2}{4\Delta\delta},\qquad
\ell\simeq 8.0934956856 .
```

The constant ℓ is the minimum transverse pulse area for the gain-corrected flip alone. The [spherical variational proof](https://github.com/GoGoKo699/Quantum-Gain-Robust-Speed-Limits/blob/main/science/robust-selectivity.md) identifies it by a unique scalar root and constructs a smooth unit-speed minimizer. Only the resonant derivative is required. The spectator test is joint and coherent at nominal gain.

## Which area enters?

For clarity, write $`x=U^\dagger ZU`$ and $`v=U^\dagger (u_xX+u_yY)U`$ as Pauli vectors. The resonant rotation obeys $`x'=x\times v`$, with v perpendicular to x. The [first-order condition](https://github.com/GoGoKo699/Quantum-Gain-Robust-Speed-Limits/blob/dfe153781c6c72a25dd61d81b478a5da2f3c4b1b/science/isotropic.md) is zero integrated v. Thus ℓ is the shortest length of an antipodal spherical arc with vanishing vector area $`\int x\times dx`$. One can lift any such arc by solving the nominal propagator equation in body coordinates and adjusting the entire waveform phase to choose the transverse axis. Either sign of the exact flip has the same minimum. A third control axis changes this geometry.

Here is an integral specification using the same variables as the variational proof. For parameter m let K and E be the complete elliptic integrals of first and second kind with parameter m. Put

```math
d=1-E/K,\qquad w=(1-2d)^{-1/2},\qquad
c=2w^2(m-d),\qquad h=2w^2\sqrt{m(1-2d)+d^2}.
```

The unique solution for $`0\lt m\lt1`$ and $`d\lt1/2`$ of

```math
\int_0^\pi
\frac{h(c-2w^2 m\cos^2 t)}{h^2-4w^2m\cos^2 t}
\frac{dt}{w\sqrt{1-m\sin^2 t}}=-\pi/3
```

has $`m\simeq0.3980660476`$ and gives $`\ell=6K/w`$. The numerator in the time law is therefore strictly above the three-axis lower bound $`5\pi^2`$ and below the three-pulse trial $`9\pi^2`$.

## Converse

By the [uniform tail estimate and subset test](result.md), every feasible waveform of duration $`T=O(\ln N)`$ satisfies

```math
\delta\ge\frac{\int_0^T |u|^2\,dt}{4\Delta}
\bigl(\ln N-O(\ln\ln N)\bigr)-o(1).
```

Indeed each spectator past $`\lceil(\ln N)^4\rceil`$ has vanishing relative angle, and the summed quadratic remainder tends to zero. A partial sum near π/2 would violate the tolerance even if the full phase wrapped. Cauchy–Schwarz gives energy at least $`\ell^2/T`$. The construction below makes restriction to logarithmic times valid for the infimum.

## A smooth stretch that removes the leading leakage

A straight stretch of an arbitrary composite drive can leave an endpoint transition amplitude of order $`1/(jT)`$. Avoid this using a smooth change of speed. Given any fixed positive η choose a nonnegative smooth function b on the unit interval, vanishing at both ends, with integral one and squared integral $`\int b^2\le 1+\eta`$. For example taper the ends of a constant plateau on sufficiently short intervals and normalize. With z the complex unit-speed optimal drive on $`[0,\ell]`$, set

```math
a(s)=\ell b(s) z\!\left(\ell\int_0^s b(v)\,dv\right),
\qquad u(t)=a(t/T)/T .
```

This preserves the entire resonant gain-dependent propagator at the endpoint by reparametrization. The amplitude and variation are both $`O_\eta(1/T)`$. Write $`Q=\int_0^1 |a|^2\,ds\le(1+\eta)\ell^2`$.

In scaled time each spectator sees detuning $`\lambda=j\Delta T`$. The [interaction-picture expansion](result.md) on a unit interval gives $`c_0(1)=1-iQ/(4\lambda)+O_\eta(\lambda^{-2})`$ and $`\sup|c_1|=O_\eta(\lambda^{-1})`$. The zero endpoints of a improve the latter bound at the terminal point to $`|c_1(1)|=O_\eta(\lambda^{-2})`$. Indeed integrate $`a c_0 e^{-i\lambda s}`$ by parts. The boundary term vanishes and the differentiated term containing $`c_0'`$ is uniformly of order $`1/\lambda`$. For the remaining term with $`a' c_0`$ integrate once more using bounded second derivative of a. The determinant-one relative propagator therefore has angle at most $`Q/(4\lambda)+O_\eta(\lambda^{-2})`$ by comparison with a diagonal rotation.

Summing yields a total angle at most $`Q H_N/(4\Delta T)+O_\eta(T^{-2})`$, where $`H_N`$ is the harmonic sum. Choose

```math
T=(1+2\eta)\ell^2 H_N/(4\Delta\delta).
```

For large N the angle is below δ and the joint test passes. Rounding up to a whole spectator period and rescaling the pulse also works, though no rounding is needed. Take the large-N limit first, then let η decrease to zero.

[Return to the project](../README.md)

[Companion analysis in Quantum-Gain-Robust-Speed-Limits](https://github.com/GoGoKo699/Quantum-Gain-Robust-Speed-Limits/blob/main/science/robust-selectivity.md). Lift a transverse trajectory to the unit sphere. Use its vector area and endpoints to test whether a proposed pulse is robust.

[Reproduce the finite checks](../verification/check_robust_selectivity.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
