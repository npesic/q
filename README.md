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
