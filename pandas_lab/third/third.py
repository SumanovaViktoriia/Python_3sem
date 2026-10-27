import pandas as pd
import matplotlib.pyplot as plt
import os

df_students = pd.read_excel('students_info.xlsx', sheet_name=0) 
df_results = pd.read_html('results_ejudge.html')[0]

df_results = df_results.rename(columns={'User': 'login'})

df = pd.merge(df_students, df_results, on='login')

task_columns = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
df[task_columns] = df[task_columns].fillna(0)

df['total_score'] = df[task_columns].sum(axis=1)

current_dir = os.path.dirname(os.path.abspath(__file__))

mean_faculty = df.groupby('group_faculty')['total_score'].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 5))
mean_faculty.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Среднее количество баллов по факультетским группам')
plt.xlabel('Группа факультета')
plt.ylabel('Средний балл')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

save_path_faculty = os.path.join(current_dir, 'mean_by_faculty.png')
plt.savefig(save_path_faculty, dpi=150, bbox_inches='tight')
print(f"Сохранен график: {save_path_faculty}")
plt.show()

mean_it = df.groupby('group_out')['total_score'].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 5))
mean_it.plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title('Среднее количество баллов по группам информатики')
plt.xlabel('Группа информатики')
plt.ylabel('Средний балл')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

save_path_it = os.path.join(current_dir, 'mean_by_it.png')
plt.savefig(save_path_it, dpi=150, bbox_inches='tight')
print(f"Сохранен график: {save_path_it}")
plt.show()

df['G'] = pd.to_numeric(df['G'], errors='coerce').fillna(0)
df['H'] = pd.to_numeric(df['H'], errors='coerce').fillna(0)

successful = df[(df['G'] > 10) | (df['H'] > 10)]

print("\n=== Студенты, прошедшие >1 теста в G или H ===")
print(successful[['login', 'group_faculty', 'group_out', 'G', 'H']].to_string(index=False))

print("\n--- Количество студентов из факультетских групп ---")
print(successful['group_faculty'].value_counts().to_string())

print("\n--- Количество студентов в группах по информатике ---")
print(successful['group_out'].value_counts().to_string())

print("\n Проблемы в данных ")
print("Строки с пустым логином в Excel были проигнорированы.")
print(f"Всего студентов в Excel: {len(df_students)}")
print(f"Всего студентов в HTML: {len(df_results)}")
print(f"Совпало логинов (было на тестировании): {len(df)}")