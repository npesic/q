"""CHSH game - quantum strategy on an IBM Quantum computer.

Hardware version of `game.py`. In the simulator version every game calls
`AerSimulator().run(circuit, shots=1)`, i.e. one job per game. On real hardware
each job waits in the queue, so 1000 games would mean 1000 queued jobs.

Instead, all four possible circuits (one per question pair (x, y)) are sent to
the QPU in ONE Sampler job. Every shot is an independent single run of its
circuit, so each game simply uses the next unused shot of the circuit that
matches its randomly chosen (x, y). This is equivalent to running the circuit
once per game, as in `game.py`.

Usage:
    python game-qpu.py           # least busy real IBM backend (uses QPU time)
    python game-qpu.py --fake    # local test on a fake (noisy simulated) backend
"""

import argparse
import random
from math import pi

from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

# IBM Runtime specific imports
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime.executor_sampler import Sampler

NUM_GAMES = 1000
QUESTIONS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def chsh_game(strategy):
    # This function runs the CHSH game, using the strategy (a function
    # from two bits to two bits), returning 1 for a win and 0 for a loss.

    # Choose x and y randomly
    x, y = random.randint(0, 1), random.randint(0, 1)

    # Use the strategy to determine a and b
    a, b = strategy(x, y)

    # Decide if the strategy wins or loses
    if (a != b) == (x & y):
        return 1  # Win
    return 0  # Lose


def chsh_circuit(x, y):
    # This function creates a `QuantumCircuit` implementing the quantum
    # strategy (including the e-bit preparation).

    qc = QuantumCircuit(2, 2)  # classical register is named "c"

    # Prepare an e-bit
    qc.h(0)
    qc.cx(0, 1)
    qc.barrier()

    # Alice's actions
    if x == 0:
        qc.ry(0, 0)
    else:
        qc.ry(-pi / 2, 0)
    qc.measure(0, 0)

    # Bob's actions
    if y == 0:
        qc.ry(-pi / 4, 1)
    else:
        qc.ry(pi / 4, 1)
    qc.measure(1, 1)

    return qc


def print_layout(backend, isa_circuit):
    # Print which physical qubit measures Alice's and Bob's answer, with the
    # backend's calibrated readout error, so a bad qubit shows up before the run.
    target = backend.target
    for inst in isa_circuit.data:
        if inst.operation.name == "measure":
            clbit = isa_circuit.find_bit(inst.clbits[0]).index
            qubit = isa_circuit.find_bit(inst.qubits[0]).index
            error = target["measure"][(qubit,)].error
            player = "Alice" if clbit == 0 else "Bob"
            print(f"{player}: physical qubit {qubit}, readout error {error:.3%}")


def run_circuits_on_backend(backend, shots):
    """
    Runs the four CHSH circuits on the backend in a single Sampler job.

    Args:
        backend: The IBM backend (real device or fake backend).
        shots (int): Shots per circuit. All PUBs in one job must share the
            same shot count, and each game uses one shot.

    Returns:
        dict: {(x, y): list of measured bitstrings, one per shot}
    """
    circuits = [chsh_circuit(x, y) for x, y in QUESTIONS]

    # Transpile to the backend's native gates and qubit connectivity (ISA circuits).
    # Level 3 picks physical qubits by their calibrated error rates. Level 1 takes
    # physical qubits 0 and 1 whenever they are connected, even if one is bad.
    pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
    isa_circuits = pm.run(circuits)
    print_layout(backend, isa_circuits[0])

    sampler = Sampler(mode=backend)
    job = sampler.run(isa_circuits, shots=shots)
    print("Job ID:", job.job_id())
    result = job.result()

    # result[i].data.c is a BitArray; get_bitstrings() keeps per-shot outcomes
    return {q: result[i].data.c.get_bitstrings() for i, q in enumerate(QUESTIONS)}


def make_quantum_strategy(measurements):
    # Returns a strategy function that, for each game, takes the next unused
    # shot of the circuit matching (x, y) - one circuit run per game.
    remaining = {q: iter(bitstrings) for q, bitstrings in measurements.items()}

    def quantum_strategy(x, y):
        bits = next(remaining[(x, y)])
        # Qiskit bitstrings are little-endian: bits[-1] is clbit 0 (Alice),
        # bits[-2] is clbit 1 (Bob)
        a, b = int(bits[-1]), int(bits[-2])
        return a, b

    return quantum_strategy


def get_backend(use_fake):
    if use_fake:
        from qiskit_ibm_runtime.fake_provider import FakeFez

        return FakeFez()

    # Load saved credentials (see use-a-qc-today/save-account.py)
    service = QiskitRuntimeService()

    # Use the least busy backend, or uncomment the loading of a specific backend like "ibm_fez".
    return service.least_busy(operational=True, simulator=False)
    # return service.backend("ibm_fez")


def main():
    parser = argparse.ArgumentParser(description="CHSH game on IBM Quantum")
    parser.add_argument("--fake", action="store_true", help="use a local fake backend")
    args = parser.parse_args()

    # Draw the four possible circuits
    for x, y in QUESTIONS:
        print(f"(x,y) = ({x},{y})")
        print(chsh_circuit(x, y))

    backend = get_backend(args.fake)
    print("Backend:", backend.name)

    # NUM_GAMES shots per circuit guarantees no circuit runs out of shots,
    # whatever the random questions turn out to be.
    measurements = run_circuits_on_backend(backend, shots=NUM_GAMES)
    quantum_strategy = make_quantum_strategy(measurements)

    total_score = 0
    for _ in range(NUM_GAMES):
        total_score += chsh_game(quantum_strategy)

    print("Fraction of games won:", total_score / NUM_GAMES)
    print("Ideal quantum value cos^2(pi/8) ~ 0.854, best classical 0.75")


if __name__ == "__main__":
    main()
