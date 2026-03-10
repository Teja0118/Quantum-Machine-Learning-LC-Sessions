from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create circuit
qc = QuantumCircuit(1,1)

# Apply Hadamard Gate 
qc.h(0)

# Measure qubit
qc.measure(0,0)

# Draw Circuit
print(qc.draw())

# Simulator
sim = AerSimulator()

# Run the circuit multiple times
result = sim.run(qc, shots = 1024).result()

# Get results
counts = result.get_counts()

# Plot histogram
plot_histogram(counts)
plt.show()

