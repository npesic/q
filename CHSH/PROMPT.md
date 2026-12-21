# CHSH game

Start from the `game.py` example code that is implementing the CHSH game in IBM qiskit to run on simulator.
Provide the similar python implementation of the code that runs on IBM quantum computer

Considerations
* Check the qiskit documentation on how to translate the obsolite `runtime.run` command that is still working in the simulator but not in the hardware coomputer.
* Keep the code from `game.py` that is implementing quantum strategy only
* Rework `AerSimulator().run(chsh_circuit(x, y), shots=1).result()` to use hardware backend
  * Check the qiskit documentation
  * Check the example in `use-a-qa-today/run-onqpu.py`
 
