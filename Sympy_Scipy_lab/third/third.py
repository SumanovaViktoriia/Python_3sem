import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import os

x = sp.Symbol('x')
y = sp.Function('y')

eq = sp.Eq(y(x).diff(x), -2 * y(x))
cond = {y(0): sp.sqrt(2)}

sol_sym = sp.dsolve(eq, y(x), ics=cond)
print("=== Символьное решение ===")
sp.pprint(sol_sym)

y_sym_func = sp.lambdify(x, sol_sym.rhs, 'numpy')

def func(x, y):
    return -2 * y

y0 = [np.sqrt(2)]
x_span = (0, 10)
x_eval = np.linspace(0, 10, 500)

sol_num = solve_ivp(func, x_span, y0, t_eval=x_eval, method='RK45')

x_num = sol_num.t
y_num = sol_num.y[0]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

y_sym_vals = y_sym_func(x_num)

ax1.plot(x_num, y_sym_vals, 'r-', linewidth=2, label='SymPy (символьное)')
ax1.plot(x_num, y_num, 'b--', linewidth=2, label='SciPy (численное)')
ax1.set_title('Решения дифференциального уравнения')
ax1.set_xlabel('x')
ax1.set_ylabel('y(x)')
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.legend()

difference = np.abs(y_sym_vals - y_num)

ax2.plot(x_num, difference, 'g-', linewidth=2)
ax2.set_title('Разность между SymPy и SciPy')
ax2.set_xlabel('x')
ax2.set_ylabel('|y_sym - y_num|')
ax2.grid(True, linestyle='--', alpha=0.7)
ax2.set_yscale('log') 

plt.tight_layout()

script_dir = os.path.dirname(os.path.abspath(__file__))

save_path = os.path.join(script_dir, 'diff_eq_solution.png')

plt.savefig(save_path, dpi=150, bbox_inches='tight')
print(f"\nГрафик успешно сохранен в: {save_path}")

plt.show()