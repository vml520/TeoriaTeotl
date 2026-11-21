"""age_count.py — the age of the universe as a count of ticks (2026-11-21).

Written to give the time essay's "Thirteen point eight billion years" numbers a script; they were first
computed inline. Arithmetic plus one standard integral — a CHECK, not a test: nothing here could have
come out otherwise once the inputs are fixed.

Inputs: the tick tau0 = sqrt(2 pi) t_P (the essay's choice G = l0 c^4 / E0), and ONE column of Planck
2018 (TT,TE,EE+lowE+lensing+BAO): H0 = 67.66 km/s/Mpc, Omega_Lambda = 0.6889, Omega_m = 0.3111,
age 13.787 Gyr. Radiation (Omega_r ~ 9e-5) is included in the age integral.

Prints: N = t0 / tau0; the Hubble time in ticks; (tau0 H0)^2; Lambda l_P^2 = 3 Omega_Lambda (H0 t_P)^2;
and Lambda l_P^2 x N^2 (the essay's "0.30"). Also re-derives the age from
t0 = integral_0^inf dz / ((1+z) H(z)), which uses only present-day parameters.
Stdlib only.
"""
from decimal import Decimal as D, getcontext
import math

getcontext().prec = 40
tP = D("5.391247e-44")                 # Planck time, s (CODATA 2018)
tau0 = (2 * D(math.pi)).sqrt() * tP     # the tick
yr = D("3.15576e7")                     # Julian year, s
Mpc_km = D("3.0856775814913673e19")
H0 = D("67.66") / Mpc_km                # s^-1
OL, Om, Or = 0.6889, 0.3111, 9.1e-5
age_Gyr = D("13.787")

t0 = age_Gyr * D("1e9") * yr
N = t0 / tau0
TH = 1 / H0
lamP = 3 * D(OL) * (H0 * tP) ** 2
print(f"tick tau0                 = {float(tau0):.6e} s")
print(f"age t0 = 13.787 Gyr       = {float(t0):.4e} s  ->  N = t0/tau0 = {float(N):.3e} ticks")
print(f"Hubble time 1/H0          = {float(TH / yr / D('1e9')):.2f} Gyr = {float(TH / tau0):.3e} ticks")
print(f"(tau0 H0)^2               = {float((tau0 * H0) ** 2):.3e}")
print(f"Lambda l_P^2              = {float(lamP):.3e}")
print(f"Lambda l_P^2 x N^2        = {float(lamP * N * N):.3f}")

# the age from present-day parameters alone: t0 = int dz / ((1+z) H(z)), via x = ln(1+z)
h0 = float(H0)
def integrand(x):
    a1 = math.exp(x)                    # 1 + z
    return 1.0 / (h0 * math.sqrt(Om * a1**3 + Or * a1**4 + OL))
n, xmax = 200000, 12.0                  # 1+z up to e^12 ~ 1.6e5; the tail beyond is negligible
hstep = xmax / n
s = integrand(0) + integrand(xmax) + sum((4 if k % 2 else 2) * integrand(k * hstep) for k in range(1, n))
t_int = s * hstep / 3
print(f"age from the integral     = {t_int / float(yr) / 1e9:.3f} Gyr (Planck quotes 13.787)")
