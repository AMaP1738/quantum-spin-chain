"""
hamiltonian.py
Builds the transverse-field Ising Hamiltonian. (Weeks 1-2)
Both the exact solver and the quantum circuit should use THIS one definition,
so you know they're solving the same problem.
"""

# TODO: imports (SparsePauliOp from qiskit.quantum_info)

# TODO: function idea: build_ising_hamiltonian(num_spins, J, h)
#   - add a ZZ term for each neighboring pair of spins (coupling, strength J)
#   - add an X term on each spin (transverse field, strength h)
#   - decide: open chain (ends not connected) or periodic (last spin connects to first)?
#   - watch the sign convention (-J and -h is common); write down which one you use
#   - return the Hamiltonian as a SparsePauliOp

# TODO: function idea: hamiltonian_as_matrix(hamiltonian)
#   - convert the SparsePauliOp to a NumPy matrix for the exact solver
#   - note: matrix size is 2^n x 2^n, so keep n small (4-6 spins)

# TODO: quick sanity checks you could do by hand:
#   - 2 spins: does the matrix look like what you'd write on paper?
#   - is the matrix Hermitian (equal to its own conjugate transpose)?
