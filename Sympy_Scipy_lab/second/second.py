import numpy as np
import matplotlib.pyplot as plt
import os

filename = 'data.txt'

with open(filename, 'r') as f:
    lines = f.readlines()

N = int(lines[0].strip())

A = []
for i in range(1, N + 1):
    row = list(map(float, lines[i].strip().split()))
    A.append(row)
A = np.array(A)

b = list(map(float, lines[N + 1].strip().split()))
b = np.array(b)

print(f"Размерность системы: {N}x{N}")

try:
    x = np.linalg.solve(A, b)
    print("\nРешение x (первые 5 значений):")
    for i in range(min(5, N)):
        print(f"x[{i}] = {x[i]:.4f}")
    print("...")
except np.linalg.LinAlgError:
    print("\nОшибка: Матрица вырождена.")
    exit()

plt.figure(figsize=(20, 6))

bars = plt.bar(range(N), x, color='skyblue', edgecolor='black', linewidth=0.5)

plt.axhline(0, color='black', linewidth=1)
plt.title(f'Решение системы {N} линейных уравнений', fontsize=14)
plt.xlabel('Индекс неизвестной (x[i])', fontsize=12)
plt.ylabel('Значение', fontsize=12)
plt.xticks(range(0, N, 5))
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()

current_dir = os.path.dirname(os.path.abspath(__file__))
save_path = os.path.join(current_dir, 'solution_barchart.png')
plt.savefig(save_path, dpi=150)
print(f"\nГрафик сохранен в: {save_path}")

plt.show()