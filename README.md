# Team Synapse Oscillator Graph

A research codebase for studying coordination, perturbation recovery, and relational structure in sparse networks of heterogeneous oscillators.

This repository is **Iteration 1** of a longer research program investigating whether local, eventually learned update rules can produce robust and interpretable organization in a substrate with no predefined geometry. The current milestone deliberately uses fixed Kuramoto-style dynamics: it establishes a reproducible baseline and a measurement suite before adaptive edges or neural update rules are introduced.

## Research question

Can local coupling produce measurable coordination and recovery in a sparse oscillator graph—and can aggregate measurements make a system appear recovered while its local relationships remain altered?

The network evolves according to

```math
\dot{\theta}_i
=
\omega_i
+
\frac{K}{d_i}
\sum_j A_{ij}\sin(\theta_j-\theta_i),
```

where \(\theta_i\) is node phase, \(\omega_i\) is intrinsic frequency, \(A\) is a symmetric sparse adjacency matrix, \(d_i\) is node degree, and \(K\) is coupling strength. States are advanced simultaneously using explicit Euler integration.

## Experiment 0

Experiment 0 compares four coupling conditions in the same seeded graph:

- \(K=0\): no coupling
- \(K=0.25\): weak coupling
- \(K=1\): moderate coupling
- \(K=2\): strong coupling

The graph contains 32 nodes with heterogeneous intrinsic frequencies. At \(t=20\), exactly 25% of the nodes are rotated by \(\pi/2\). Each perturbed trajectory is compared with an unperturbed control initialized with the same graph, phases, and frequencies.

Three complementary measurements are recorded:

- **Global coherence**: the Kuramoto order parameter \(r\), measuring population-level phase alignment.
- **Velocity dispersion**: the population standard deviation of instantaneous phase velocity.
- **Edge-phase RMSE**: the wrapped root-mean-square difference between perturbed and control phase relationships over graph edges.

### Key result

In this seeded realization, stronger coupling produced faster macroscopic and structural recovery. The weakly coupled condition revealed the most important distinction: global coherence and velocity dispersion moved back toward their control values while edge-phase RMSE remained elevated and oscillatory.

**Agreement in aggregate observables did not guarantee recovery of the network's local relational structure.**

![Experiment 0 edge-phase comparison](experiments/experiment_0/results/edge_phase_difference.png)

These are single-realization results, not yet population-level claims. Replication across graph and perturbation seeds is the next experimental step.

The full experiment contract and interpretation are in [experiments/experiment_0.md](experiments/experiment_0.md).

## Installation

Python 3.11 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m pip install pytest
```

Run the tests:

```bash
python -m pytest
```

Run the Experiment 0 scripts from the repository root:

```bash
python experiments/experiment_0/coupling_sweep.py
python experiments/experiment_0/paired_control.py
python experiments/experiment_0/edge_phase_difference.py
```

Generated figures are written to `experiments/experiment_0/results/`.

## Repository structure

```text
src/oscillator_graph/
  network.py              # Oscillator dynamics and perturbations
  metrics.py              # Edge-relative structural error
experiments/
  experiment_0.md         # Experimental question, conditions, and results
  experiment_0/
    coupling_sweep.py
    paired_control.py
    edge_phase_difference.py
    results/
tests/
  test_metrics.py         # Metric invariance and sensitivity tests
```

The edge-phase tests verify that the metric:

- is zero for identical networks,
- is invariant to uniform global phase rotation, and
- detects a partial rotation that changes local phase relationships.

## Research roadmap

The present fixed-rule system is a controlled substrate baseline. Planned extensions are:

1. Replicate recovery measurements across graph and perturbation seeds.
2. Quantify reaction magnitude, cumulative disruption, and recovery duration.
3. Introduce adaptive edge weights under explicit connectivity budgets.
4. Replace hand-designed plasticity with learned local neural update rules.
5. Interpret which local signals and learned mechanisms support coordination, memory, and recovery.
6. Study emergent topology, recurrence, predictive compression, and effective dimension.

The longer-term Team Synapse program asks whether increasingly capable, language-free agents can be realized entirely through lawful substrate dynamics—without hidden memory, privileged observations, or external action channels. That stage is future work; this repository currently establishes the dynamical and measurement foundations needed to evaluate it responsibly.

## Status

**Iteration 1:** fixed sparse oscillator dynamics, controlled perturbations, paired controls, complementary macro- and edge-level recovery measurements, and metric tests.
