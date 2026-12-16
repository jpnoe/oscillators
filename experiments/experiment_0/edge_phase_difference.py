import random

import matplotlib.pyplot as plt

from oscillator_graph import OscillatorNetwork, edge_phase_error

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
coherence_errors = {}
velocity_std_errors = {}
phase_errors = {}

for k in coupling:
    print(f"\nRunning condition K={k}")
    times[k] = []
    coherence_errors[k] = []
    velocity_std_errors[k] = []
    phase_errors[k] = []

    network_no_perturb = OscillatorNetwork(
        n=n,
        coupling_strength=k,
        seed=network_seed,
    )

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

        perturbed_coherence = network.coherence()
        perturbed_velocity_std = network.velocity_std()
        control_coherence = network_no_perturb.coherence()
        control_velocity_std = network_no_perturb.velocity_std()

        coherence_error = abs(perturbed_coherence - control_coherence)
        velocity_error = abs(perturbed_velocity_std - control_velocity_std)
        phase_error = edge_phase_error(network, network_no_perturb)

        times[k].append(time)
        coherence_errors[k].append(coherence_error)
        velocity_std_errors[k].append(velocity_error)
        phase_errors[k].append(phase_error)

        if step % print_every == 0 or step == perturb_step:
            print(
                f"K={k:<4} "
                f"t={time:5.2f} "
                f"coherence_error={coherence_error:.8f} "
                f"velocity_std_error={velocity_error:.8f} "
                f"phase_error={phase_error:.8f}"
            )

        # There is no next state to calculate after the final observation.
        if step < steps:
            network.timestep(interval)
            network_no_perturb.timestep(interval)


fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(11, 4))

colors = ["blue", "red", "green", "brown"]

for i, k in enumerate(coupling):
    ax1.plot(times[k], coherence_errors[k], color=colors[i], label=k)
    ax2.plot(times[k], velocity_std_errors[k], color=colors[i], label=k)
    ax3.plot(times[k], phase_errors[k], color=colors[i], label=k)

ax1.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax1.set_title("Absolute Coherence Deviation")
ax1.set_xlabel("Time")
ax1.set_ylabel("Deviation")
ax1.set_ylim(0.0, 1.05)
ax1.grid(alpha=0.2)
ax1.legend()

ax2.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax2.set_title("Absolute Velocity-Dispersion Deviation")
ax2.set_xlabel("Time")
ax2.set_ylabel("Deviation")
ax2.grid(alpha=0.2)
ax2.legend()

ax3.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax3.set_title("Edge Phase RMSE")
ax3.set_xlabel("Time")
ax3.set_ylabel("RMSE (radians)")
ax3.grid(alpha=0.2)
ax3.legend()

fig.suptitle(f"Experiment 0 — Edge Phase Difference")
plt.tight_layout()
plt.savefig("experiments/experiment_0/results/edge_phase_difference.png")
plt.show()
