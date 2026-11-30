"""Semi-empirical mass formula (Weizsaecker) — nuclear binding fixture.

B = aV*A - aS*A^(2/3) - aC*Z(Z-1)/A^(1/3) - aA*(A-2Z)^2/A + delta(A,Z)

Coefficients (MeV): aV=15.8, aS=18.3, aC=0.714, aA=23.2,
pairing: +12/sqrt(A) even-even, -12/sqrt(A) odd-odd, 0 odd-A.

Run:  python3 code/nuclear_binding.py
"""
import math

A_V, A_S, A_C, A_A = 15.8, 18.3, 0.714, 23.2


def pairing_term(A, Z):
    N = A - Z
    if A % 2 == 0 and Z % 2 == 0:
        return 12.0 / math.sqrt(A)
    if A % 2 == 0:  # odd-odd
        return -12.0 / math.sqrt(A)
    return 0.0


def binding_energy(A, Z):
    return (A_V * A - A_S * A ** (2 / 3)
            - A_C * Z * (Z - 1) / A ** (1 / 3)
            - A_A * (A - 2 * Z) ** 2 / A
            + pairing_term(A, Z))


def binding_per_nucleon(A, Z):
    return binding_energy(A, Z) / A


if __name__ == "__main__":
    for name, A, Z in [("He-4", 4, 2), ("C-12", 12, 6), ("O-16", 16, 8),
                       ("Fe-56", 56, 26), ("Ni-62", 62, 28),
                       ("U-235", 235, 92), ("U-238", 238, 92)]:
        print(f"{name:>7}: B={binding_energy(A, Z):8.1f} MeV   B/A={binding_per_nucleon(A, Z):6.3f} MeV")
    # find peak of B/A over A=2..240 (symmetric matter approx Z=A/2)
    best = max(range(2, 241), key=lambda a: binding_per_nucleon(a, round(a / 2)))
    print(f"\nsymmetric-matter B/A peak at A={best}: {binding_per_nucleon(best, best//2):.3f} MeV")
