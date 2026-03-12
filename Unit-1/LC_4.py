from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

sim = AerSimulator()

# Pauli-X
qc_x = QuantumCircuit(1,1)
qc_x.x(0)
qc_x.measure(0,0)

print("X Gate Circuit")
print(qc_x.draw())

result = sim.run(qc_x, shots=1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()


# Pauli-Y
qc_y = QuantumCircuit(1,1)
qc_y.y(0)
qc_y.measure(0,0)

print("Y Gate Circuit")
print(qc_y.draw())

result = sim.run(qc_y, shots=1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()


# Pauli-Z
qc_z = QuantumCircuit(1,1)
qc_z.z(0)
qc_z.measure(0,0)

print("Z Gate Circuit")
print(qc_z.draw())

result = sim.run(qc_z, shots=1024).result()
counts = result.get_counts()

plot_histogram(counts)
plt.show()