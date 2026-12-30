# Time to flip one spin without disturbing its neighbors

**Each distant spin barely changes its population. Why does a larger register need a longer pulse?** The small phase left on each spectator falls inversely with its detuning. In a coherent register those phases add.

Take one resonant spin and N noninteracting spectators with offsets Δ, 2Δ, …, NΔ. A common transverse pulse has bounded amplitude and bounded variation per unit time. It must flip the resonant spin exactly and preserve the free motion of all spectators within global half-diamond error ε. At fixed spacing and fixed tolerance between zero and one, the minimum duration satisfies

```math
T_N\sim\frac{\pi^2\ln N}{4\Delta\arcsin\epsilon}.
```

A rectangular pulse lasting an integer number of free periods attains this coefficient. The converse covers shaped two-quadrature pulses, including waveforms redesigned at each register size.

**The phase convention matters.** If each spectator can receive a free separate phase correction, a duration independent of N suffices at the same fixed error. The proof gives both estimates and explains the change when the target flip can also be imperfect.


## Further reading and checks

Read the [proof and references](science/result.md) or follow the [30 learning milestones](learning/README.md). The [verification script](verification/check.py) runs with `python3 verification/check.py`.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Selective control with gain correction

The leading logarithmic time coefficient for a gain-corrected resonant flip is the squared minimum robust area divided by 4Δ arcsin ε. The gain constraint applies to the resonant propagator.

[Derivation](science/robust-selectivity.md) · [Quantum-Gain-Robust-Speed-Limits](https://github.com/GoGoKo699/Quantum-Gain-Robust-Speed-Limits)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
