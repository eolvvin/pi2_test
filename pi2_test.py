import numpy as np

PI = np.pi

# Corrected signs: c negative for oscillatory dynamics
c = -PI / 2.0  # negative
d = 1.0        # positive
Phi0 = 1.0

# Solve using analytic solution for simple harmonic oscillator
# For Phi > 0: Phi'' = (Phi - d*Phi0)/c = -(Phi - d*Phi0)/|c|
# This is SHO around Phi = d*Phi0 with frequency omega = 1/sqrt(|c|)
# Solution: Phi(t) = d*Phi0 + A*cos(omega*t + phi)

omega = 1.0 / np.sqrt(abs(c))
print(f"c = {c:.6f}")
print(f"d = {d:.6f}")
print(f"omega = {omega:.6f}")
print(f"Period = {2*PI/omega:.6f}")
print(f"Equilibrium: Phi = {d*Phi0} (for Phi>0), Phi = {-d*Phi0} (for Phi<0)")

# For initial conditions Phi(0)=0, Phi'(0)=v0>0:
# The field starts at 0 and enters Phi>0 region
# Phi(t) = d*Phi0 + A*cos(omega*t + phi)
# Phi(0) = 0 => d*Phi0 + A*cos(phi) = 0 => cos(phi) = -d*Phi0/A
# Phi'(0) = v0 => -omega*A*sin(phi) = v0

# The solution oscillates around d*Phi0.
# It crosses zero when d*Phi0 + A*cos(omega*t + phi) = 0
# This happens at two times per cycle if A > d*Phi0.
# The peak is at Phi = d*Phi0 + A (when cos = 1).
# The peak occurs at omega*t + phi = 0, so t_peak = -phi/omega.
# Zero crossings at omega*t + phi = +/- arccos(-d*Phi0/A)

# For a symmetric oscillator, the peak is exactly halfway between
# the two zero crossings in each half-cycle.
# Rise time = t_peak - t_zero1
# Fall time = t_zero2 - t_peak
# These are EQUAL for a simple harmonic oscillator.

print("\nFor a simple harmonic oscillator:")
print("The waveform is SYMMETRIC within each half-cycle.")
print("T_rise = T_fall regardless of omega.")
print("The ratio T_rise/T_fall = 1.")
print(f"The parameter ratio |c|/|d| = {abs(c/d):.6f} = pi/2")
print("But this does NOT produce waveform asymmetry.")
print("The pi/2 ratio is a PARAMETER ratio, not a waveform ratio.")

# Verify with numerical integration
dt = 0.0001
n_steps = 200000

phi = 0.0
dphi = 1.0
zero_crossings = []
prev_sign = 0

for i in range(n_steps):
    t = i * dt
    ddphi = (phi - d * Phi0 * np.sign(phi)) / c
    dphi_half = dphi + 0.5 * dt * ddphi
    phi_new = phi + dt * dphi_half
    ddphi_new = (phi_new - d * Phi0 * np.sign(phi_new)) / c
    dphi_new = dphi_half + 0.5 * dt * ddphi_new
    
    new_sign = 1 if phi_new > 0 else (-1 if phi_new < 0 else 0)
    if prev_sign != 0 and new_sign != 0 and prev_sign != new_sign:
        zero_crossings.append(t)
    prev_sign = new_sign if phi_new != 0 else prev_sign
    
    phi, dphi = phi_new, dphi_new
    
    if len(zero_crossings) >= 6:
        break

print(f"\nNumerical verification:")
print(f"Zero crossings: {len(zero_crossings)}")
if len(zero_crossings) >= 4:
    for i in range(min(3, len(zero_crossings)//2)):
        t1 = zero_crossings[2*i]
        t2 = zero_crossings[2*i+1]
        duration = t2 - t1
        midpoint = (t1 + t2) / 2.0
        print(f"Positive half-cycle {i}: duration={duration:.4f}, midpoint={midpoint:.4f}")
        print(f"  If symmetric, peak at midpoint (t={midpoint:.4f})")
        print(f"  Half-duration = {duration/2:.4f}")