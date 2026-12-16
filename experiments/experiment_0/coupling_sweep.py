import random

import matplotlib.pyplot as plt

from oscillator_graph import OscillatorNetwork

n = 32
coupling = [0.0, 0.25, 1.0, 2.0]
duration = 40.0
interval = 0.01

network_seed = 7
perturb_seed = 11
perturb_fraction = 0.25
perturb_time = duration / 2.0

# Select exactly 25% of the nodes reproducibly.
perturb_rng = random.Random(perturb_seed)
perturb_count = round(n * perturb_fraction)
perturbed_indices = sorted(
    perturb_rng.sample(range(n), perturb_count)
)

steps = round(duration / interval)
perturb_step = round(perturb_time / interval)
print_every = round(1.0 / interval)  # Once per simulated second

times = {}
coherence_values = {}
velocity_std_values = {}

for k in coupling:
    print(f"\nRunning condition K={k}")
    times[k] = []
    coherence_values[k] = []
    velocity_std_values[k] = []

    network = OscillatorNetwork(
        n=n,
        coupling_strength=k,
        seed=network_seed,
    )

    for step in range(steps + 1):
        time = step * interval

        # Perturb first so this observation captures the immediate effect.
        if step == perturb_step:
            network.perturb(perturbed_indices)
            print(f"Perturbed nodes at t={time:.2f}: {perturbed_indices}")

        coherence = network.coherence()
        velocity_std = network.velocity_std()

        times[k].append(time)
        coherence_values[k].append(coherence)
        velocity_std_values[k].append(velocity_std)

        if step % print_every == 0 or step == perturb_step:
            print(
                f"K={k:<4} "
                f"t={time:5.2f} "
                f"coherence={coherence:.8f} "
                f"velocity_std={velocity_std:.8f}"
            )

        # There is no next state to calculate after the final observation.
        if step < steps:
            network.timestep(interval)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

colors = ["blue", "red", "green", "brown"]

for i, k in enumerate(coupling):
    ax1.plot(times[k], coherence_values[k], color=colors[i], label=k)
    ax2.plot(times[k], velocity_std_values[k], color=colors[i], label=k)

ax1.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax1.set_title("Global Coherence")
ax1.set_xlabel("Time")
ax1.set_ylabel("Kuramoto Order Parameter")
ax1.set_ylim(0.0, 1.05)
ax1.grid(alpha=0.2)
ax1.legend()

ax2.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax2.set_title("Phase-Velocity Dispersion")
ax2.set_xlabel("Time")
ax2.set_ylabel("Standard Deviation")
ax2.grid(alpha=0.2)
ax2.legend()

fig.suptitle(f"Experiment 0 — Coupling Sweep")
plt.tight_layout()
plt.savefig("experiments/experiment_0/results/coupling_sweep.png")
plt.show()
