import math
import torch

class OscillatorNetwork:
    def __init__(
        self,
        n: int,
        coupling_strength: float,
        connection_probability: float = 0.15,
        mean_frequency: float = 1.0,
        frequency_std: float = 0.1,
        seed: int = 0,
    ):
        if n < 2:
            raise ValueError("n must be at least 2")

        if not 0.0 <= connection_probability <= 1.0:
            raise ValueError("connection_probability must be between 0 and 1")

        self.n = n
        self.coupling_strength = coupling_strength

        generator = torch.Generator()
        generator.manual_seed(seed)

        # Random positions around the phase circle: [0, 2π)
        self.phase = (
            torch.rand(n, generator=generator, dtype=torch.float64)
            * 2.0
            * math.pi
        )

        # Each oscillator has a slightly different natural speed.
        self.natural_frequency = (
            mean_frequency
            + frequency_std
            * torch.randn(n, generator=generator, dtype=torch.float64)
        )

        # adjacency[i, j] == 1 means i and j influence one another.
        random_values = torch.rand(
            (n, n),
            generator=generator,
            dtype=torch.float64,
        )

        # Generate only the upper triangle, then mirror it.
        upper_triangle = torch.triu(
            (random_values < connection_probability).to(torch.float64),
            diagonal=1,
        )

        self.adjacency = upper_triangle + upper_triangle.T

        # Ensure that no oscillator is completely isolated.
        for i in range(n):
            if self.adjacency[i].sum() == 0:
                j = int(
                    torch.randint(
                        low=0,
                        high=n - 1,
                        size=(1,),
                        generator=generator,
                    ).item()
                )

                # Convert a sample from [0, n-2] into any index except i.
                if j >= i:
                    j += 1

                self.adjacency[i, j] = 1.0
                self.adjacency[j, i] = 1.0

        self.degree = self.adjacency.sum(dim=1).clamp_min(1.0)

    def phase_velocity(self) -> torch.Tensor:
        """
        Calculate every oscillator's instantaneous angular velocity
        from the same phase snapshot.
        """

        # phase_difference[i, j] = phase[j] - phase[i]
        phase_difference = (
            self.phase.unsqueeze(0)
            - self.phase.unsqueeze(1)
        )

        neighbor_pull = (
            self.adjacency * torch.sin(phase_difference)
        ).sum(dim=1)

        # Dividing by degree prevents highly connected nodes from
        # automatically receiving a much stronger total influence.
        normalized_pull = neighbor_pull / self.degree

        return (
            self.natural_frequency
            + self.coupling_strength * normalized_pull
        )

    def velocity_std(self) -> float:
        return self.phase_velocity().std(correction=0).item()

    def timestep(self, interval: float) -> torch.Tensor:
        """
        Advance every oscillator simultaneously by one Euler step.
        """

        velocity = self.phase_velocity()

        self.phase = torch.remainder(
            self.phase + velocity * interval,
            2.0 * math.pi,
        )

        return self.phase.clone()

    def coherence_tensor(self) -> torch.Tensor:
        """
        Kuramoto order parameter.

        0 means phases are widely dispersed.
        1 means phases are perfectly aligned.
        """
        mean_x = torch.cos(self.phase).mean()
        mean_y = torch.sin(self.phase).mean()

        return torch.hypot(mean_x, mean_y)

    def coherence(self) -> float:
        return self.coherence_tensor().item()

    def perturb(
        self,
        indices,
        offset: float = math.pi / 2.0,
    ) -> None:
        """
        Rotate selected oscillators by a controlled phase offset.
        """
        indices = torch.as_tensor(indices, dtype=torch.long)

        self.phase[indices] = torch.remainder(
            self.phase[indices] + offset,
            2.0 * math.pi,
        )