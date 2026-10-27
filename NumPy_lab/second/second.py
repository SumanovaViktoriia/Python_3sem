import numpy as np
import matplotlib.pyplot as plt
import os

def moving_average(data, window_size=10):
    filtered = np.zeros_like(data, dtype=float)
    for i in range(len(data)):
        start_idx = max(0, i - window_size + 1)
        window = data[start_idx:i+1]
        filtered[i] = np.mean(window)
    return filtered

data_dir = 'signals'
files = ['signal01.dat', 'signal02.dat', 'signal03.dat']

fig, axes = plt.subplots(3, 1, figsize=(12, 10))
fig.suptitle('Фильтрация сигналов (Скользящее среднее, шаг 10)', fontsize=16)

for i, filename in enumerate(files):
    file_path = os.path.join(data_dir, filename)
    
    try:
        data = np.loadtxt(file_path)
    except Exception as e:
        print(f"Ошибка при чтении {filename}: {e}")
        continue

    smoothed_data = moving_average(data, window_size=10)

    ax = axes[i]

    ax.plot(data, color='gray', alpha=0.5, label='Исходные данные (шум)')
    ax.plot(smoothed_data, color='blue', linewidth=2, label='Скользящее среднее')
    
    ax.set_title(f'Файл: {filename}')
    ax.set_xlabel('Время (отсчет)')
    ax.set_ylabel('Значение')
    ax.legend(loc='upper right')
    ax.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()

save_path = os.path.join(os.path.dirname(__file__), 'results.png')
plt.savefig(save_path, dpi=150, bbox_inches='tight')
print(f"График успешно сохранён в файл: {save_path}")

plt.show()