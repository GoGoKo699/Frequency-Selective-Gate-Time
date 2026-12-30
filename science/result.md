# A logarithmic time law for one shared drive

A far-off-resonant spin hardly changes its population, yet it acquires a small phase. Those phases fall inversely with detuning. A coherent register can detect their sum. The main step is to control that sum even when the pulse is redesigned for every register size.

## The target and controls

Use angular frequencies with $`\hbar=1`$. In the rotating frame the spins are independent and experience the same two transverse controls,

```math
H_j(t)=\tfrac12[j\Delta Z+u_x(t)X+u_y(t)Y],
\quad j=0,\ldots,N,\qquad u=u_x+i u_y .
```

Here $`\Delta\gt0`$ is fixed. For pulse duration $`T`$ require $`|u|\le A`$ and $`\mathrm{Var}_{[0,T]}(u)\le L T`$ for fixed positive $`A,L`$. Variation is the supremum of sums of absolute increments over partitions. The proof also allows a fixed additive constant in this bound. Piecewise constant controls are admissible. Counting endpoint switches from and to zero does not affect the leading law.

The resonant spin must undergo the exact channel of $`-iX`$. Each spectator should evolve as if undriven. There is no local phase compensation, individually addressed pulse, additional interaction or auxiliary system. Use a single deterministic waveform. Write $`U_j`$ for the actual propagator and $`U_{\rm free,j}=\exp(-ij\Delta TZ/2)`$. The error is half the diamond norm of the difference between the joint channel and the channel of

```math
(-iX)\otimes\bigotimes_{j=1}^N U_{\rm free,j}.
```

This tests arbitrary coherent inputs, including external references. For fixed $`0\lt\epsilon\lt1`$ let $`T_N`$ be the infimum duration giving error at most $`\epsilon`$. With $`\delta=\arcsin\epsilon`$ and natural logarithms,

```math
\boxed{\displaystyle \lim_{N\to\infty}\frac{T_N}{\ln N}
=\frac{\pi^2}{4\Delta\delta}.}
```

The largest detuning increases with the number of spectators.

## When individual phases add

The relative unitary $`V_j=U_{\rm free,j}^\dagger U_j`$ has determinant one. Up to an overall sign its eigenvalues are $`e^{\pm i\alpha_j}`$ with $`0\le\alpha_j\le\pi/2`$. Overall signs do not change a channel. If the sum of the half-angles is at most $`\pi/2`$, the joint error is exactly the sine of their sum.

Indeed the output trace distance for a pure test state on register and reference is $`\sqrt{1-|\langle V\rangle|^2}`$ for the joint relative unitary $`V`$, with the reference implicit. Mixed test states cannot increase the maximum by convexity. This is the unitary case of channel discrimination, see [Watrous, Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/). The expectation is a convex combination of eigenvalues. If the total angle is $`s\le\pi/2`$, every eigenvalue has real part at least $`\cos s`$, and an equal superposition of the two extreme eigenvectors attains this real value.

For **any subset** with summed angle $`s`$, a superposition of the two opposite extreme product eigenvectors on the subset, with all other spins in eigenstates, gives error $`|\sin s|`$. This avoids inferring a bound from a sum that might wrap around the circle. For a collection with individual angles uniformly $`o(1)`$, a total reaching $`\pi/2`$ has a partial sum within $`o(1)`$ of $`\pi/2`$. Its error would approach one. Under fixed tolerance below one the total on such a collection is therefore at most $`\delta`$ for all sufficiently large $`N`$.

## A pulse that attains the bound

Take $`T=2\pi m/\Delta`$ with positive integer $`m`$. A constant real drive $`g=\pi/T`$ flips the active spin exactly. For each spectator free evolution is a scalar sign. Diagonalizing the constant Hamiltonian gives the residual angle before folding,

```math
\beta_j=\frac{T}{2}\left(\sqrt{(j\Delta)^2+g^2}-j\Delta\right)
=\frac{Tg^2}{2(\sqrt{(j\Delta)^2+g^2}+j\Delta)}
\le \frac{\pi^2}{4Tj\Delta}.
```

Choose the first allowed period at or above $`\pi^2 H_N/(4\Delta\delta)`$, where $`H_N=\sum_{j=1}^N1/j`$. Increase by a fixed number of periods if needed for the amplitude and variation limits. The angles sum to at most $`\delta`$. Since $`H_N=\ln N+O(1)`$ this proves the upper bound.

## The unavoidable phase for any allowed pulse

Put $`E=\int_0^T|u|^2dt`$. Transferring the north pole of the Bloch sphere to the south pole uses path length at least $`\pi`$. The resonant Bloch speed is at most $`|u|`$, hence

```math
E\ge \frac1T\left(\int_0^T |u|\,dt\right)^2\ge\frac{\pi^2}{T}.
```

For detuning $`\omega\gt0`$ start in the upper computational basis state. Its interaction-picture amplitudes satisfy

```math
i\dot c_0=\tfrac12\bar u\,e^{i\omega t}c_1,\qquad
i\dot c_1=\tfrac12 u\,e^{-i\omega t}c_0,\qquad
(c_0(0),c_1(0))=(1,0).
```

We prove, with constants depending only on the control bounds,

```math
\sup_t |c_1(t)|\le C\frac{1+T}{\omega},\qquad
c_0(T)=1-\frac{iE}{4\omega}
+O\!\left(\frac{(1+T)^2}{\omega^2}\right).
```

Set $`f=u c_0`$. Since $`|c_0|\le1`$ and $`|\dot c_0|\le A/2`$, its variation is at most $`LT+A^2T/2`$. Integration by parts gives

```math
c_1(t)=\frac{f(t)e^{-i\omega t}-f(0)
-\int_{(0,t]}e^{-i\omega s}\,df(s)}{2\omega}.
```

Use a right-continuous version with endpoint values given by interior limits. The expression holds off jumps and suffices in all time integrals. It gives the first estimate. Substitute this identity in the equation for $`c_0`$. For the endpoint and variation terms use

```math
\sup_{0\le s\le t\le T}
\left|\int_s^t\bar u(v)e^{i\omega v}\,dv\right|
\le \frac{2A+LT}{\omega}.
```

This is another integration by parts. Exchanging the order of integration against the finite variation measure bounds both remainder terms by $`C(1+T)^2/\omega^2`$. Thus uniformly in $`t`$,

```math
c_0(t)=1-\frac{i}{4\omega}\int_0^t |u(v)|^2c_0(v)\,dv
+O((1+T)^2/\omega^2).
```

For $`\omega\ge1+T`$ this gives $`\sup_t |c_0(t)-1|\le C(1+T)/\omega`$ because $`|c_0|\le1`$. Replacing $`c_0`$ inside the integral by one now gives the claim. For smaller frequencies enlarge the constant using $`E\le A^2T`$ and $`|c_0|\le1`$. The proof uses no assumption about the spectrum of the chosen waveform.

## Summing the far-detuned tail

It suffices to consider feasible durations $`T\le C_0\ln N`$ for a sufficiently large fixed $`C_0`$ by the rectangular construction. Keep only spectators $`j\ge J_N=\lceil(\ln N)^4\rceil`$. On this tail the relative matrices approach identity uniformly, since the first column tends to $`(1,0)^T`$ and the second column is fixed by the determinant-one condition. Their angles are uniformly small. The diagonal entry $`c_0(T)`$ lies on the segment between the two eigenvalues, hence

```math
\alpha_j\ge|\mathrm{Im}\,c_0(T)|
\ge \frac{E}{4j\Delta}-C\frac{(1+T)^2}{(j\Delta)^2}.
```

The tail error sum is $`O((\ln N)^2/J_N)=o(1)`$. The subset argument gives

```math
\delta\ge\sum_{j=J_N}^N\alpha_j
\ge \frac{\pi^2}{4\Delta T}
\left(\ln N-O(\ln\ln N)\right)-o(1).
```

These estimates are uniform over all feasible pulses in the time range. Taking the infimum gives the lower limit.

## Two changes of convention

**Allowing the target to miss its flip.** If the only constraint is global half-diamond tolerance, let $`a`$ be the resonant relative eigenangle after folding. Necessarily $`a\le\delta`$. Its output on the north pole lies within Bloch angle $`2a`$ of the south pole, so the energy lower bound becomes $`(\pi-2a)^2/T`$. The same tail argument, starting the partial sums at $`a`$, leaves at most $`\delta-a`$ for the spectators. The rectangular construction with area $`\pi-2a`$ matches this lower bound. The leading time coefficient becomes

```math
\min_{0\le a\lt\delta}\frac{(\pi-2a)^2}{4\Delta(\delta-a)}.
```

Indeed the omitted errors above are uniform and the numerator is bounded below by $`(\pi-2\delta)^2\gt0`$, so a sequence with bounded $`T/\ln N`$ cannot have $`a\to\delta`$. Differentiation gives the minimum at $`a=0`$ when $`\delta\le\pi/4`$ and at $`a=2\delta-\pi/2`$ otherwise.

**Free independent phase corrections.** For the exact rectangular pulse put $`R_j=\sqrt{(j\Delta)^2+g^2}`$. The residual spectator unitary is

```math
V_j=\cos\beta_j I-i\sin\beta_j (j\Delta Z+gX)/R_j.
```

Its operator distance to $`e^{-i\beta_j Z}`$ is at most $`2g\beta_j/(j\Delta)`$ by the triangle inequality. After a separate compensating phase per spin, summing these errors in a tensor-product telescoping estimate gives $`O(1/(T\Delta)^2)`$ uniformly in $`N`$. Operator norm error bounds channel half-diamond error. Thus a large enough fixed number of periods suffices with this added resource.

## Scope and antecedents

[Theis, Motzoi and Wilhelm](https://arxiv.org/abs/1509.04152) shape pulses in a crowded two-qutrit system with two tones. [Haase et al.](https://arxiv.org/abs/1708.09611) use soft modulation to suppress off-resonant interactions. [Cai et al.](https://arxiv.org/abs/2511.02249) demonstrate shared control in a double-transmon architecture. These motivate the selectivity problem. The present bound concerns an ideal spin ladder under one shared transverse waveform. Device-specific coupling, leakage levels, available phase updates and shrinking line spacings can change the answer.

[Two signed leakage detunings](https://github.com/GoGoKo699/Spectator-Leakage-Phase-Threshold) lead to a different cancellation question. [Refocusing parallel interactions](https://github.com/GoGoKo699/Quantum-Refocusing-Pulse-Cost) charges addressed pulses on an interacting array. Here the accumulation arises even though every spin is independent of every other spin during the gate.

The [verification script](../verification/check.py) checks lab-frame matrix products, the tail expansion for a complex pulse and the difference between coherent phase and population error using only the Python standard library.
