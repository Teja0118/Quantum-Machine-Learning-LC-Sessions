from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit.quantum_info import Statevector
import matplotlib.pyplot as plt

# Prepate |0> State
qc0 = QuantumCircuit(1,1)

# Qubit is automatically initialized to |0>
qc0.measure(0,0)

print(qc0.draw())

sim = AerSimulator()
result = sim.run(qc0, shots=1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()

# Prepate |1> state using Pauli-X gate
qc1 = QuantumCircuit(1,1)

qc1.x(0) # Pauli-X gate
qc1.measure(0,0)

print(qc1.draw())

result = sim.run(qc1, shots = 1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()

# Create superposition using Hadamard Gate
qcH = QuantumCircuit(1,1)

qcH.h(0) # Hadamard Gate
qcH.measure(0,0)

print(qcH.draw())

result = sim.run(qcH, shots = 1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()

qc = QuantumCircuit(1)
qc.h(0)

state = Statevector.from_instruction(qc)

plot_bloch_multivector(state)
plt.show()