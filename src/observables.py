"""
observables.py
The quantities you measure, defined once and shared by the exact and quantum code.
(Weeks 2-3)
"""

# TODO: imports (SparsePauliOp, numpy)

# TODO: function idea: magnetization_operator(num_spins)
#   - average of Z on every spin
#   - return as a SparsePauliOp (works for both the Estimator and the matrix version)

# TODO: function idea: expectation_from_statevector(operator, state)
#   - compute <psi|O|psi> for the exact solver

# TODO (optional, Week 3): function idea: entanglement_entropy(state, num_spins)
#   - split the chain into a left half and a right half
#   - compute the entropy of one half (look up "partial trace" and "von Neumann entropy")
