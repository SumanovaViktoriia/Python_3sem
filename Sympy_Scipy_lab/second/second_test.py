import numpy as np
import matplotlib.pyplot as plt
import os

test_data = """3
3 2 0
1 -1 0
0 5 1
2 4 -1"""

filename = 'system.txt'
with open(filename, 'w') as f:
    f.write(test_data)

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

print("Матрица A:")
print(A)
print("\nВектор b:", b)

try:
    x = np.linalg.solve(A, b)
    print("\nРешение x:")
    for i, val in enumerate(x):
        print(f"x[{i}] = {val:.4f}")
except np.linalg.LinAlgError:
    print("\nОшибка: Матрица вырождена.")
    exit()

plt.figure(figsize=(10, 6))

bars = plt.bar(range(N), x, color='skyblue', edgecolor='black')

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval, f'{yval:.2f}', 
             ha='center', va='bottom' if yval > 0 else 'top')

plt.axhline(0, color='black', linewidth=1)
plt.title('Решение системы линейных уравнений', fontsize=14)
plt.xlabel('Индекс неизвестной (x[i])', fontsize=12)
plt.ylabel('Значение', fontsize=12)
plt.xticks(range(N), [f'x[{i}]' for i in range(N)])
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()

current_dir = os.path.dirname(os.path.abspath(__file__))
save_path = os.path.join(current_dir, 'test_barchart.png')
plt.savefig(save_path, dpi=150)
print(f"\nГрафик сохранен в: {save_path}")

plt.show()