import sympy as sp

lam = sp.Symbol('lambda')
mu = sp.Symbol('mu')
rho = sp.Symbol('rho')

M = sp.zeros(9, 9)

M[0, 3] = -1 / rho
M[1, 4] = -1 / rho
M[2, 5] = -1 / rho

M[3, 0] = -(lam + 2 * mu)
M[4, 1] = -mu
M[5, 2] = -mu

M[6, 0] = -lam
M[8, 0] = -lam

eigenvalues = M.eigenvals()

print("Собственные значения матрицы:")
for val, mult in eigenvalues.items():
    print(f"λ = {val} (кратность: {mult})")