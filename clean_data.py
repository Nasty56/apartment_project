import pandas as pd
import numpy as np

print("🔄 Загружаем исходные данные...")
df = pd.read_csv('apartments_data.csv')

print(f"Изначальный размер данных: {df.shape[0]} строк")


anomalies = df[df['price_rub'] < 15000]
print(f"\n⚠️ Найдено аномалий (цена < 15000): {len(anomalies)} шт.")
print(anomalies[['id', 'district', 'price_rub']])


df_clean = df[df['price_rub'] >= 15000].copy()
print(f"Размер данных после удаления аномалий: {df_clean.shape[0]} строк")


print("\n🔍 Пропуски до очистки:")
print(df_clean.isnull().sum())


median_metro = df_clean['metro_distance_min'].median()
df_clean['metro_distance_min'] = df_clean['metro_distance_min'].fillna(median_metro)
print(f"   -> Пропуски в 'metro_distance_min' заполнены медианой: {median_metro} мин.")


mode_furniture = df_clean['has_furniture'].mode()[0]
df_clean['has_furniture'] = df_clean['has_furniture'].fillna(mode_furniture)
print(f"   -> Пропуски в 'has_furniture' заполнены модой: '{mode_furniture}'")


output_file = 'apartments_clean.csv'
df_clean.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f"\n✅ Готово! Очищенные данные сохранены в файл: {output_file}")
print("\nПервые 5 строк очищенных данных:")
print(df_clean.head())