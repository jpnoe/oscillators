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
coherence_errors = {}
velocity_std_errors = {}

for k in coupling:
    print(f"\nRunning condition K={k}")
    times[k] = []
    coherence_errors[k] = []
    velocity_std_errors[k] = []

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

        times[k].append(time)
        coherence_errors[k].append(coherence_error)
        velocity_std_errors[k].append(velocity_error)

        if step % print_every == 0 or step == perturb_step:
            print(
                f"K={k:<4} "
                f"t={time:5.2f} "
                f"coherence_error={coherence_error:.8f} "
                f"velocity_std_error={velocity_error:.8f}"
            )

        # There is no next state to calculate after the final observation.
        if step < steps:
            network.timestep(interval)
            network_no_perturb.timestep(interval)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

colors = ["blue", "red", "green", "brown"]

for i, k in enumerate(coupling):
    ax1.plot(times[k], coherence_errors[k], color=colors[i], label=k)
    ax2.plot(times[k], velocity_std_errors[k], color=colors[i], label=k)

ax1.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax1.set_title("Coherence Deviation from Control")
ax1.set_ylabel(r"$|r_{\mathrm{perturbed}} - r_{\mathrm{control}}|$")
ax1.set_xlabel("Time")
ax1.set_ylim(0.0, 0.25)
ax1.grid(alpha=0.2)
ax1.legend()

ax2.axvline(perturb_time, color="black", linestyle="--", alpha=0.6)
ax2.set_title("Velocity-Dispersion Deviation from Control")
ax2.set_ylabel(r"$|\sigma_{v,p} - \sigma_{v,c}|$")
ax2.set_xlabel("Time")
ax2.grid(alpha=0.2)
ax2.legend()

fig.suptitle("Experiment 0 — Paired-Control Recovery")
plt.tight_layout()
plt.savefig("experiments/experiment_0/results/paired_control.png")
plt.show()
