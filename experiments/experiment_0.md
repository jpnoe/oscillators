### Experiment

#### Question
Does local coupling produce measurable coordination and recovery in a sparse graph of heterogeneous oscillators?

#### Conditions
- Same graph, frequencies, and initial phases in every run.
- No coupling.
- Weak coupling.
- Moderate coupling.
- Strong coupling.

#### Intervention
- At a fixed time, shift 25% of the nodes by random phase offsets.

#### Measurements
- Global coherence.
- Average-frequency variance.
- Pairwise phase-locking.
- Time required to recover after perturbation.

#### Predictions
- \(K=0\): velocity dispersion should remain essentially constant because phase perturbations cannot affect velocity without coupling.
- \(K=0.25\): partial coordination and weak/slow recovery.
- \(K=1\): strong recovery like we already observed.
- \(K=2\): faster recovery, but a larger instantaneous velocity spike because coupling applies a stronger correction.

### Results
For \(K=1.0\), the network converged from \(r\approx0.41\) to near-global phase coherence. During initial synchronization, velocity dispersion exhibited a secondary transient peak around \(t\approx5.5\), accompanied by a change in the coherence slope, possibly indicating staged cluster recruitment or a phase-slip event. Perturbing 25% of nodes by \(\pi/2\) at \(t=20\) reduced coherence to approximately \(0.78\) and increased velocity dispersion to approximately \(0.47\); the network subsequently returned near its pre-perturbation state.

Increasing coupling produced distinct coordination regimes. With \(K=0\), oscillators remained uncoupled and phase-velocity dispersion was invariant to phase perturbation. \(K=0.25\) produced partial, nonstationary coordination without phase locking during the observation window. \(K=1\) and \(K=2\) produced near-global phase locking and robust post-perturbation recovery, with stronger coupling yielding faster convergence and an approximately proportional increase in the immediate corrective velocity response.

Paired-control comparisons showed that increasing coupling produced stronger immediate corrective velocity responses and faster macroscopic recovery. \(K=1\) and \(K=2\) returned rapidly toward their control trajectories, while \(K=0.25\) recovered slowly. With \(K=0\), phase perturbation caused persistent coherence deviation but no velocity-dispersion deviation, demonstrating that velocity synchronization metrics alone cannot detect phase-configuration disruption. Aggregate recovery metrics may also conceal persistent microscopic differences, motivating an edge-relative phase metric.

Root mean squared error for edge phase difference showed that just because the macroscopic measures showed recovery did not mean the local relationships between oscillators recovered. Notably, with \(K=0.25\), both coherence and velocity dispersion were approaching full recovery following the perturbation, whereas edge phase difference RMSE indicated that the system had not recovered to the state it would be in without the perturbation.Edge phase RMSE distinguished macroscopic recovery from structural recovery. With \(K=0\), the edge-phase error remained constant because no coupling mechanism existed to restore displaced phase relationships. Stronger coupling conditions \(K=1\) and \(K=2\) recovered toward their matched controls, with \(K=2\) recovering faster. In contrast, for \(K=0.25\), global coherence and phase-velocity dispersion approached their control values while edge phase RMSE remained elevated and oscillatory. This demonstrates that agreement in aggregate observables does not necessarily imply recovery of the network’s local relational structure.