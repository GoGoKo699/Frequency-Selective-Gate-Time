# How does a common pulse act on each transition?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 2 and 3.

A single spectator can be close to idle while a superposition of two product eigenstates detects a large relative phase. Use channel distinguishability to turn that observation into a bound on the sum of spectator errors before estimating the drive time.

The first 8 steps establish the objects needed to ask **how does a common pulse act on each transition?** The remaining 22 develop the argument for **which small spectator errors add coherently?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Write the one-spin rotating-frame Hamiltonian for each spectral line.

**M02** · Identify the exact target channel including the spectator drift.

**M03** · Translate the transverse field to a complex waveform.

**M04** · Compute variation for a rectangular pulse with and without endpoint jumps.

**M05** · Derive the Bloch speed bound at resonance.

**M06** · Use the path length to lower-bound integrated pulse energy.

**M07** · Find the two eigenphases of a determinant-one relative unitary.

**M08** · Derive the pure-state overlap test for two unitary channels.

## Which small spectator errors add coherently?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Compute the joint spectral arc for a product of spectator unitaries.

**M10** · Select a subset of spins to avoid a wrapped phase sum.

**M11** · Identify commensurate durations for the equally spaced ladder.

**M12** · Solve the constant-drive spectator dynamics.

**M13** · Rationalize the difference between driven and free frequencies.

**M14** · Use harmonic numbers to choose the pulse duration.

**M15** · Check the active flip and the peak and variation bounds.

**M16** · Derive the interaction-picture amplitude equations.

**M17** · Bound the total variation of the driven upper amplitude times the waveform.

**M18** · Integrate the lower amplitude by parts including jump terms.

**M19** · Estimate an oscillatory integral on every subinterval.

**M20** · Exchange the variation integral with the time integral.

**M21** · Recover the leading diagonal phase using the integral equation.

**M22** · Check the sign with an independent lab-frame propagator.

**M23** · Extract an eigenangle bound from one diagonal entry.

**M24** · Choose a far-detuned tail with summable remainders.

**M25** · Prove uniform smallness of the tail angles.

**M26** · Combine the energy cost and the harmonic tail into a lower bound.

**M27** · Take the infimum over feasible pulses and compare the constants.

**M28** · Optimize the allowed target angle when inexact flips are permitted.

**M29** · Derive the uniform error after independent phase compensation.

**M30** · Compare the verification script’s population and coherent errors.

**Application.** Compare the sum of spectator eigenangles with the energy of a smooth stretched pulse. [Check the argument](../science/robust-selectivity.md).

[Return to the result](../README.md)

## Selective control with gain correction

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§1.1.2–1.1.3 and 3.3.1–3.3.3. Compare the sum of spectator eigenangles with the energy of a smooth stretched pulse. Then follow the [joint argument](../science/robust-selectivity.md).
