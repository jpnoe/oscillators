import pytest
from oscillator_graph import OscillatorNetwork, edge_phase_error

def test_identical_networks_zero_error():
    network_seed = 7
    n = 32
    k = 2.0

    network_1 = OscillatorNetwork(
        n=n,
        seed=network_seed,
        coupling_strength=k
    )

    network_2 = OscillatorNetwork(
        n=n,
        seed=network_seed,
        coupling_strength=k
    )

    assert edge_phase_error(network_1, network_2) == pytest.approx(0.0, abs=1e-12)


def test_all_rotated_zero_error():
    network_seed = 7
    n = 32
    k = 2.0

    network_1 = OscillatorNetwork(
        n=n,
        seed=network_seed,
        coupling_strength=k
    )

    network_2 = OscillatorNetwork(
        n=n,
        seed=network_seed,
        coupling_strength=k
    )

    network_2.perturb(range(n))

    assert edge_phase_error(network_1, network_2) == pytest.approx(0.0, abs=1e-12)

def test_partial_rotation_changes_edge_phases():
    network_1 = OscillatorNetwork(
        n=32,
        seed=7,
        coupling_strength=2.0,
    )

    network_2 = OscillatorNetwork(
        n=32,
        seed=7,
        coupling_strength=2.0,
    )

    network_2.perturb([0])

    assert edge_phase_error(network_1, network_2) > 0.0