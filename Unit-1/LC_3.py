from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create circuit with 2 qubits and 2 classical bits
qc = QuantumCircuit(2,2)

# Apply Hadamard gate
qc.h(0)

# Apply CNOT gate
qc.cx(0,1)

# Measure both qubits
qc.measure([0,1],[0,1])

# Draw circuit
print(qc.draw())

# Simulator
sim = AerSimulator()

# Execute circuit
result = sim.run(qc, shots=1024).result()

# Get measurement results
counts = result.get_counts()

# Plot histogram
plot_histogram(counts)
plt.show()