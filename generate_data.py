import pandas as pd
import numpy as np
import os


np.random.seed(42)
n = 300

districts = ['Центральный', 'Северный', 'Южный', 'Западный', 'Восточный']
rooms = ['Студия', '1', '2', '3']


data = {
    'id': range(1, n + 1),
    'district': np.random.choice(districts, n),
    'rooms': np.random.choice(rooms, n, p=[0.3, 0.4, 0.2, 0.1]),
    'area_sqm': np.round(np.random.normal(45, 15, n), 1),
    'metro_distance_min': np.random.randint(2, 25, n),
    'has_furniture': np.random.choice(['Да', 'Нет'], n, p=[0.7, 0.3]),
    'floor': np.random.randint(1, 17, n)
}

df = pd.DataFrame(data)


base_price = df['area_sqm'] * 800
district_mult = df['district'].map({'Центральный': 1.5, 'Западный': 1.2, 'Северный': 1.0, 'Южный': 0.9, 'Восточный': 0.85})
room_mult = df['rooms'].map({'Студия': 0.9, '1': 1.0, '2': 1.3, '3': 1.6})
metro_penalty = df['metro_distance_min'] * 50

df['price_rub'] = np.round((base_price * district_mult * room_mult) - metro_penalty + np.random.normal(0, 3000, n))
df['price_rub'] = df['price_rub'].astype(int)


df.loc[np.random.choice(n, 10, replace=False), 'metro_distance_min'] = np.nan

df.loc[np.random.choice(n, 5, replace=False), 'has_furniture'] = np.nan


df.loc[0, 'price_rub'] = 5000


file_path = 'apartments_data.csv'
df.to_csv(file_path, index=False, encoding='utf-8-sig')

print(f"Файл '{file_path}' успешно создан в папке: {os.path.abspath(file_path)}")
print("\nПервые 5 строк данных:")
print(df.head())