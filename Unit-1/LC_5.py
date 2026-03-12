from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create circuit
qc = QuantumCircuit(2,2)

# Superposition
qc.h([0,1])

# Oracle (mark |11>)
qc.cz(0,1)

# Diffusion operator
qc.h([0,1])
qc.x([0,1])

qc.h(1)
qc.cx(0,1)
qc.h(1)

qc.x([0,1])
qc.h([0,1])

# Measurement
qc.measure([0,1],[0,1])

# Draw circuit
print(qc.draw())

# Simulator
sim = AerSimulator()

# Execute
result = sim.run(qc, shots=1024).result()
counts = result.get_counts()

# Plot histogram
plot_histogram(counts)
plt.show()