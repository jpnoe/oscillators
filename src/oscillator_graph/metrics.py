import torch

from .network import OscillatorNetwork


def edge_phase_error(
    perturbed: OscillatorNetwork,
    control: OscillatorNetwork,
) -> float:
    if perturbed.n != control.n:
        raise ValueError("Networks must contain the same number of nodes.")

    if not torch.equal(perturbed.adjacency, control.adjacency):
        raise ValueError("Networks must have identical adjacency matrices.")

    phase_difference_perturbed = (
        perturbed.phase.unsqueeze(0)
        - perturbed.phase.unsqueeze(1)
    )

    phase_difference_control = (
        control.phase.unsqueeze(0)
        - control.phase.unsqueeze(1)
    )

    raw_error = (
        phase_difference_perturbed
        - phase_difference_control
    )

    wrapped_error = torch.atan2(
        torch.sin(raw_error),
        torch.cos(raw_error),
    )

    # True only for actual edges above the diagonal.
    edge_mask = torch.triu(
        perturbed.adjacency.bool(),
        diagonal=1,
    )

    edge_errors = wrapped_error[edge_mask]

    if edge_errors.numel() == 0:
        raise ValueError("Cannot measure edge error in a graph with no edges.")

    root_mean_squared_error = torch.sqrt(
        torch.mean(edge_errors**2)
    )

    return root_mean_squared_error.item()