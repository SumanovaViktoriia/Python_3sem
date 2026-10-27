import pandas as pd
import matplotlib.pyplot as plt

filename = 'flights.csv'
df = pd.read_csv(filename)

summary = df.groupby('CARGO').agg(
    flights_count=('CARGO', 'size'),
    total_price=('PRICE', 'sum'),
    total_weight=('WEIGHT', 'sum')
).reset_index()

summary = summary.sort_values(by='flights_count', ascending=False)

print("Авиакомпании статистика")
print(summary.to_string(index=False))

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

axes[0].bar(summary['CARGO'], summary['flights_count'], color='skyblue')  # ← CARGO
axes[0].set_title('Количество рейсов')
axes[0].set_ylabel('Штук')

axes[1].bar(summary['CARGO'], summary['total_price'], color='lightgreen')
axes[1].set_title('Полная стоимость грузов')
axes[1].set_ylabel('Сумма')

axes[2].bar(summary['CARGO'], summary['total_weight'], color='salmon')
axes[2].set_title('Полная масса грузов')
axes[2].set_ylabel('Вес')

for ax in axes:
    ax.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('cargo_summary.png', dpi=150, bbox_inches='tight')
print("\nГрафик сохранён в файл cargo_summary.png")
plt.show()