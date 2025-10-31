# Experiment No. 6 – Implement a multi-qubit circuit with CNOT and SWAP gates

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Step 1: Create a 6-qubit quantum circuit
qc = QuantumCircuit(6)

# Step 2: Apply CNOT (CX) gates
qc.cx(0, 1)  # CNOT with qubit 0 as control, qubit 1 as target
qc.cx(2, 3)
qc.cx(4, 5)

# Step 3: Apply SWAP gates
qc.swap(0, 5)
qc.swap(1, 4)
qc.swap(2, 3)

# Step 4: Measure all qubits
qc.measure_all()

# Step 5: Visualize circuit
print(qc.draw("text"))

# Step 6: Simulate using AerSimulator
simulator = AerSimulator()
compiled_circuit = transpile(qc, simulator)
job = simulator.run(compiled_circuit, shots=1024)
result = job.result()

# Step 7: Get measurement counts
counts = result.get_counts()
print("Measurement outcomes:", counts)

# Step 8: Plot histogram of results
plot_histogram(counts)
plt.show()