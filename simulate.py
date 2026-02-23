import numpy as np
import matplotlib.pyplot as plt

# Parameters
g = 9.81  # Gravity (m/s^2)
v0 = 20  # Initial velocity (m/s)
angles = [15, 30, 45, 60, 75]  # Angles in degrees

# Simulate trajectories
plt.figure(figsize=(10, 6))

def simulate_trajectory(angle):
    theta = np.radians(angle)  # Convert angle to radians
    t_flight = 2 * v0 * np.sin(theta) / g  # Time of flight
    t = np.linspace(0, t_flight, num=500)  # Time samples

    x = v0 * np.cos(theta) * t  # Horizontal distance
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2  # Vertical distance
    return x, y

for angle in angles:
    # Get (x, y) for the current angle
    x, y = simulate_trajectory(angle)
    plt.plot(x, y, label=f'{angle}°')

# Plot settings
plt.title('Trajectories of a Ball Thrown at Different Angles')
plt.xlabel('Distance (m)')
plt.ylabel('Height (m)')
plt.axhline(0, color='black', linewidth=0.5, linestyle='--')
plt.legend()
plt.grid()
plt.savefig('trajectory_plot.png')
