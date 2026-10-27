import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os

filename = 'data.txt' 

try:
    u_initial = np.loadtxt(filename)
    u_initial = u_initial.flatten() 
except Exception as e:
    print(f"Ошибка при чтении файла {filename}: {e}")
    exit()

N = len(u_initial)
steps = 255

all_states = [u_initial.copy()]
u_current = u_initial.copy()

for step in range(1, steps + 1):
    shifted_u = np.roll(u_current, 1)
    u_current = u_current - 0.5 * (u_current - shifted_u)
    all_states.append(u_current.copy())

fig, ax = plt.subplots(figsize=(10, 6))
line, = ax.plot([], [], color='blue', linewidth=2)

all_values = np.concatenate(all_states)
ax.set_ylim(np.min(all_values) - 1, np.max(all_values) + 1)
ax.set_xlim(0, N - 1)

ax.set_title('Эволюция процесса', fontsize=16)
ax.set_xlabel('Координата x', fontsize=12)
ax.set_ylabel('Значение u(x)', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.7)

step_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=14,
                    bbox=dict(facecolor='white', alpha=0.8))

def update(frame):
    y_data = all_states[frame]
    line.set_data(np.arange(N), y_data)
    step_text.set_text(f'Шаг: {frame} / {steps}')
    return line, step_text

# ИЗМЕНЕНИЕ ЗДЕСЬ: blit=False вместо blit=True
ani = animation.FuncAnimation(fig, update, frames=len(all_states), 
                              interval=30, blit=False)

save_path = os.path.join(os.path.dirname(__file__), 'evolution.gif')
print("Начинаю сохранение GIF... ")
ani.save(save_path, writer='pillow')
print(f"Готово! Анимация сохранена в: {save_path}")

plt.show()