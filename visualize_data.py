import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

print("Загружаем очищенные данные для визуализации...")
df = pd.read_csv('apartments_clean.csv')

df['price_per_sqm'] = df['price_rub'] / df['area_sqm']

plt.figure(figsize=(10, 6))
district_order = df.groupby('district')['price_per_sqm'].mean().sort_values().index

sns.barplot(data=df, x='price_per_sqm', y='district', order=district_order, color='skyblue', errorbar=None)

plt.title('Средняя цена за м² по районам', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Цена за м² (руб.)', fontsize=12)
plt.ylabel('Район', fontsize=12)
plt.tight_layout()
plt.savefig('chart_1_price_by_district.png', dpi=300, bbox_inches='tight')
print("График 1 сохранен как 'chart_1_price_by_district.png'")
plt.close()

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='area_sqm', y='price_rub', hue='district', palette='Set2', alpha=0.7, s=60)

plt.title('Зависимость общей цены аренды от площади квартиры', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Площадь (м²)', fontsize=12)
plt.ylabel('Цена аренды (руб.)', fontsize=12)
plt.legend(title='Район', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('chart_2_price_vs_area.png', dpi=300, bbox_inches='tight')
print("График 2 сохранен как 'chart_2_price_vs_area.png'")
plt.close()

plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='has_furniture', y='price_rub', palette='pastel')

plt.title('Распределение цен в зависимости от наличия мебели', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Наличие мебели', fontsize=12)
plt.ylabel('Цена аренды (руб.)', fontsize=12)
plt.tight_layout()
plt.savefig('chart_3_furniture_impact.png', dpi=300, bbox_inches='tight')
print("График 3 сохранен как 'chart_3_furniture_impact.png'")
plt.close()

print("\nВсе визуализации успешно созданы и сохранены в папке проекта!")