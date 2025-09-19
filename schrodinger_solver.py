import numpy as np

def solve_equation(params):
    """
    Simulates quantum particle behavior by solving the time-dependent Schrodinger equation.
    Includes a known numerical integration bug for demonstration.

    Parameters:
    params (dict): A dictionary containing simulation parameters:
                   - 'initial_wave_function': numpy array, initial state of the wave function
                   - 'potential': numpy array, potential energy landscape
                   - 'dt': float, time step
                   - 'total_time': float, total simulation time
                   - 'dx': float, spatial step

    Returns:
    numpy array: The wave function at the end of the simulation.
    """
    psi = params['initial_wave_function']
    potential = params['potential']
    dt = params['dt']
    total_time = params['total_time']
    dx = params['dx']

    num_steps = int(total_time / dt)
    num_points = len(psi)

    # Constants (simplified for demonstration)
    hbar = 1.0  # Reduced Planck constant
    m = 1.0     # Mass of the particle

    # Time evolution loop
    for t_step in range(num_steps):
        # Apply potential term (V*psi)
        psi_potential = psi * np.exp(-1j * potential * dt / hbar)

        # Apply kinetic term (d^2/dx^2 psi) using finite difference
        # This is where the numerical instability bug will be introduced.
        # A simple forward difference for the second derivative can be unstable.
        # For a stable solution, one would typically use a Crank-Nicolson method or similar.
        # Here, we'll use a naive central difference that can become unstable.
        d2psi_dx2 = np.zeros_like(psi, dtype=complex)
        for i in range(1, num_points - 1):
            d2psi_dx2[i] = (psi[i+1] - 2 * psi[i] + psi[i-1]) / (dx**2)

        # Boundary conditions (simple zero for now)
        d2psi_dx2[0] = 0
        d2psi_dx2[num_points - 1] = 0

        # Update wave function (simplified Euler-like integration for kinetic term)
        # This explicit update can lead to instability.
        psi_kinetic = psi - (1j * hbar / (2 * m)) * d2psi_dx2 * dt

        # Combine potential and kinetic updates (this is a very naive split-step)
        psi = psi_potential * psi_kinetic # This combination is also problematic

        # Normalize wave function (important for quantum mechanics)
        psi = psi / np.sqrt(np.sum(np.abs(psi)**2) * dx)

        # Introduce a subtle bug: for certain parameters, the normalization might fail
        # or the wave function might grow unbounded due to the explicit integration.
        # For example, if dt is too large, the kinetic term update can cause oscillations
        # that grow. The bug is in the explicit finite difference and Euler-like integration.
        if np.any(np.isnan(psi)) or np.any(np.isinf(psi)):
            print(f"Numerical instability detected at time step {t_step}")
            break

    return psi

if __name__ == "__main__":
    # Example usage:
    # Define spatial grid
    L = 10.0  # System size
    N = 100   # Number of spatial points
    dx = L / N
    x = np.linspace(0, L, N)

    # Initial wave function (Gaussian wave packet)
    x0 = L / 2
    sigma = L / 10
    initial_psi = np.exp(-(x - x0)**2 / (2 * sigma**2))
    initial_psi = initial_psi / np.sqrt(np.sum(np.abs(initial_psi)**2) * dx) # Normalize

    # Potential (simple harmonic oscillator)
    k = 0.1 # Spring constant
    potential_energy = 0.5 * k * (x - L/2)**2

    # Simulation parameters
    sim_params = {
        'initial_wave_function': initial_psi,
        'potential': potential_energy,
        'dt': 0.01,       # Time step
        'total_time': 1.0, # Total simulation time
        'dx': dx
    }

    print("Starting simulation...")
    final_wave_function = solve_equation(sim_params)
    print("Simulation finished.")

    # You can plot the results here to visualize the wave function
    # import matplotlib.pyplot as plt
    # plt.plot(x, np.abs(initial_psi)**2, label='Initial |psi|^2')
    # plt.plot(x, np.abs(final_wave_function)**2, label='Final |psi|^2')
    # plt.legend()
    # plt.show()