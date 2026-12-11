# IBM Runtime specific imports
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime.executor_sampler import Sampler


# Syntax for first saving your token.  Delete these lines after saving your credentials.
def save_account():
    QiskitRuntimeService.save_account(
        channel="ibm_quantum_platform",
        token="YOUR_TOKEN_HERE",
        overwrite=True,
        set_as_default=True,
    )
save_account()
service = QiskitRuntimeService(channel="ibm_quantum_platform")


