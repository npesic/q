# Quantum Computing with Qiskit

```
https://pypi.org/project/qiskit/
```

## Python Virtual Environment
```
https://docs.python.org/3.10/tutorial/venv.html
```

```
python -m venv qiskit
source qiskit/bin/activate
```

## use-a-qc-today

**Build and run your first quantum program**

By Olivia Lanes

https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program

### Dependencies

```
pip install qiskit qiskit-ibm-runtime qiskit-aer
```

### First circuit (program)

Build your first program in phased approach:

* Install dependences
* Version check
  * `use-a-qc-today/version-check.py`
* Bell state (phi-plus) - print out the circuit
  * `use-a-qc-today/bell-state.py`
* Run sym
  * `use-a-qc-today/run-sym.py`
* Set runtime - a one time setup
  * `use-a-qc-today/save-account.py`
* Run on QPU
  * `use-a-qc-today/run-on-qpu.py`

The results are saved as png images.

### First experiment (Using Estimator)

* code is in: `use-a-qc-today/first-quantum-experiment`
* first just create the `phi-minus` Bell state and print it
* second is to use the Bell state, add the Hamiltonian, connect backend, transpile it for the backend, set the estimater and run

The end result is to get the value that represent the estimated `ground energy level` for the quantum state and given Hamiltonian (represents the horizontal field strength)

### References

```
https://quantum.cloud.ibm.com/composer
```

## CHSH game

* `CHSH/game.py` - CHSH game on the simulator (`AerSimulator`), quantum and classical strategy
* `CHSH/game-qpu.py` - quantum strategy only, runs on an IBM Quantum computer

```
python game-qpu.py           # least busy real IBM backend (uses QPU time)
python game-qpu.py --fake    # local test on a fake (noisy simulated) backend
```

Win condition: `a XOR b = x AND y`. Ideal quantum win rate is `cos^2(pi/8) ~ 0.854`, best classical is `0.75`.
A local run on the `FakeFez` backend won `0.832` of 1000 games (lower than ideal because of the simulated hardware noise).

### From simulator to hardware

`game.py` calls `AerSimulator().run(chsh_circuit(x, y), shots=1)` once per game. On hardware this would be
1000 jobs, each waiting in the queue. `game-qpu.py` uses the `Sampler` primitive instead
(`qiskit_ibm_runtime.executor_sampler`): the circuits are transpiled for the backend
(`generate_preset_pass_manager` with `optimization_level=3`) and submitted in **one job**.
Before submitting, the script prints the physical qubits chosen for Alice and Bob with their readout errors.

Terms:

* **circuit** - the instructions. There are only 4 different ones, one per question pair `(x, y)`
  (Alice's angle depends only on `x`, Bob's only on `y`)
* **shot** - one execution on the QPU: qubits are reset, a fresh entangled pair is prepared,
  both qubits are measured and one answer `(a, b)` is produced

Every game needs one shot, so every game uses its own fresh entangled pair in all versions below.
The versions differ only in hardware overhead.

Sampler constraint: all circuits (PUBs) in one job must use the **same number of shots**.

### Three possible implementations

**1. 4 circuits x 1000 shots, 4000 shots in total (implemented in `game-qpu.py`)**

The questions are drawn after the job finishes, so in the worst case all 1000 games draw the same `(x, y)`.
Each circuit therefore gets `NUM_GAMES` shots. Each game uses the next unused shot of its circuit.

* Pros
  * only 4 circuits to transpile, upload and load on the QPU
  * `chsh_game()` stays unchanged (questions are drawn inside the game, as in `game.py`)
  * shots are cheap: a 2-qubit circuit shot takes a few hundred microseconds, 4000 shots is around a second
* Cons
  * about 3000 shots are never used (each pair comes up about 250 times on average)
  * not a literal copy of `game.py`

**2. 1000 circuits x 1 shot**

Draw the 1000 questions first, build the matching circuit for each game and submit all 1000 circuits
with `shots=1` in one job.

* Pros
  * a literal copy of `game.py`: one circuit run per game
  * no unused shots
* Cons
  * every circuit has to be loaded on the QPU control electronics, 1000 times instead of 4.
    This per-circuit overhead is more expensive than extra shots, so it likely uses more QPU time
  * 1000 circuits to transpile on the local machine (or transpile 4 and reuse them, which needs extra code)
  * about 250x more circuits to upload and results to download
  * `chsh_game()` needs to change, because the questions are drawn before the job

**3. 4 circuits x max count shots, about 1100 shots in total**

Draw the 1000 questions first, count how many times each `(x, y)` comes up and set `shots` to the
largest count (around 270).

* Pros
  * the most efficient: 4 circuits like version 1, and almost no unused shots
* Cons
  * `chsh_game()` needs to change, because the questions are drawn before the job
  * slightly more code than version 1

**Summary**

| | 1. 4 x 1000 (current) | 2. 1000 x 1 | 3. 4 x max count |
|---|---|---|---|
| circuits loaded on the QPU | 4 | 1000 | 4 |
| shots executed | 4000 | 1000 | ~1100 |
| unused shots | ~3000 | 0 | ~100 |
| literal copy of `game.py` | no | yes | no |
| `chsh_game()` unchanged | yes | no | no |
| expected QPU time | low | likely highest | lowest |

Rule of thumb on IBM hardware: many shots of few circuits are cheaper than few shots of many circuits.
The real cost can be compared with `sampler.run(..., dry_run=True)`, which estimates usage without
running on the QPU (processed on IBM's servers, access may be restricted).

### First hardware run: 0.71 win rate (bad qubit)

The first run on `ibm_fez` (job `dck86nu3bgfs73dq1350`, 2026-12-20) used `optimization_level=1` and won only
`0.69` of all 4000 shots (`0.71` in the 1000 games), below the classical `0.75`.
With 1000 games the statistical spread is only about `±0.011`, so this was not bad luck.

Per circuit, Alice's answer was a fair coin (`P(a=1) ~ 0.5`), but Bob's was `1` only about 29% of the time
in all four circuits. CHSH value `S = 1.52` (ideal `2.83`, classical limit `2`).

Cause: at `optimization_level=1` the transpiler first tries the trivial layout (circuit qubits 0 and 1 on
physical qubits 0 and 1). They are connected, so it was accepted without looking at error rates.
The calibration taken 20 minutes before the run:

| player | physical qubit | readout error | P(read 0 \| was 1) |
|---|---|---|---|
| Alice | q0 | 1.9% | 3.1% |
| Bob | q1 | **31.5%** | **48.8%** |

Bob's `1` was read as `0` about half the time, which destroys the correlation the quantum strategy relies on.
`FakeFez` did not show this because its stored calibration snapshot has a healthy q1.

Levels 2 and 3 choose qubits by their calibrated error rates. Against the same calibration:

| level | Alice | Bob | CZ error |
|---|---|---|---|
| 1 | q0 (1.9%) | q1 (31.5%) | 0.77% |
| 2 or 3 | q142 (0.4%) | q143 (0.4%) | 0.18% |

Fix: `game-qpu.py` now uses `optimization_level=3` and prints the chosen qubits and their readout errors
before submitting. On `FakeFez` this raised the win rate from `0.802` (level 1) to `0.832` (level 3).

Lesson: on real hardware, check which physical qubits the transpiler picked. Calibration changes daily,
and one bad qubit is enough to push a quantum result below the classical limit.
