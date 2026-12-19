"""
hardware.py
Runs a small version of the circuit on real IBM quantum hardware. (Week 4)
"""

# TODO: imports (QiskitRuntimeService, Estimator from qiskit_ibm_runtime, transpiler)

# TODO: account setup
#   - save your IBM API key ONCE using QiskitRuntimeService's save_account (check the docs)
#   - NEVER paste your key into this file or commit it to GitHub

# TODO: function idea: pick_backend()
#   - choose the least busy real device available on the free plan

# TODO: function idea: run_on_hardware(num_spins, J, h, times, num_steps)
#   - keep it small: 2-4 spins, few Trotter steps (deep circuits = too much noise)
#   - transpile the circuit for the chosen device
#   - submit the job(s) and save the job ID so you can get results later
#   - return the magnetization values

# TODO: save the raw results to results/ right away (queue time is long, don't lose them!)
# TODO: note down the device name, date, and number of shots for the README
