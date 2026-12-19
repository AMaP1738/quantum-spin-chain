"""
trotter.py
Builds the Trotterized quantum circuit and runs it on the simulator. (Week 3)
"""

# TODO: imports (QuantumCircuit, PauliEvolutionGate, LieTrotter, Estimator primitive,
#                your hamiltonian and observables modules)

# TODO: function idea: build_trotter_circuit(hamiltonian, t, num_steps)
#   - start from the same initial state as exact.py
#   - split total time t into num_steps small steps (dt = t / num_steps)
#   - repeat one Trotter step num_steps times
#   - return the circuit
#   - try: draw the circuit for 2 spins and 1 step; does it make sense?

# TODO: function idea: run_trotter(num_spins, J, h, times, num_steps)
#   - for each time: build the circuit, run it with the Estimator, get magnetization
#   - return the list of magnetization values (same format as run_exact!)

# TODO: experiments to run (save the plots to results/):
#   - same times, different num_steps -> how does the error change?
#   - same settings, different num_spins -> how does the circuit depth grow?
#   - optional: compare first-order vs. second-order Suzuki-Trotter
