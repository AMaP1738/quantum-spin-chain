"""
exact.py
The classical "answer key": exact time evolution with a matrix exponential. (Week 2)
"""

# TODO: imports (numpy, scipy.linalg.expm, your hamiltonian module)

# TODO: function idea: initial_state(num_spins)
#   - pick a starting state (e.g. all spins up = |00...0>)
#   - write down WHY you chose it in a comment

# TODO: function idea: evolve_exact(hamiltonian_matrix, state, t)
#   - apply exp(-i H t) to the starting state
#   - return the evolved state vector

# TODO: function idea: run_exact(num_spins, J, h, times)
#   - loop over the list of times
#   - for each time, evolve the state and measure magnetization (use observables.py)
#   - return the list of magnetization values

# TODO: check: magnetization at t = 0 should match your starting state
# TODO: check: is the state's length (norm) still 1 after evolving?
