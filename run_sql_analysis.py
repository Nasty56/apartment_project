import pandas as pd
import sqlite3

print("Подключаемся к базе данных SQLite и загружаем очищенные данные...")


conn = sqlite3.connect('apartments.db')


df_clean = pd.read_csv('apartments_clean.csv')
df_clean.to_sql('apartments', conn, index=False, if_exists='replace')
print("Данные успешно загружены в таблицу 'apartments'\n")


query_1 = """
          SELECT
              district AS 'Район',
              ROUND(AVG(price_rub * 1.0 / area_sqm), 0) AS 'Средняя_цена_за_м2',
              ROUND(AVG(price_rub), 0) AS 'Средняя_цена_аренды',
              COUNT(id) AS 'Количество_объявлений'
          FROM apartments
          GROUP BY district
          ORDER BY 'Средняя_цена_за_м2' DESC; \
          """

print("ЗАПРОС 1: Средняя цена за м² по районам")
print(pd.read_sql_query(query_1, conn).to_markdown(index=False))
print("-" * 60)


query_2 = """
          WITH RankedApartments AS (
              SELECT
                  district,
                  rooms,
                  area_sqm,
                  price_rub,
                  metro_distance_min,
                  ROUND(price_rub * 1.0 / area_sqm, 0) AS price_per_sqm,
                  ROW_NUMBER() OVER(PARTITION BY district ORDER BY (price_rub * 1.0 / area_sqm) ASC) as rn
              FROM apartments
          )
          SELECT
              district AS 'Район',
              rooms AS 'Комнаты',
              area_sqm AS 'Площадь',
              price_rub AS 'Цена',
              metro_distance_min AS 'Минут_до_метро',
              price_per_sqm AS 'Цена_за_м2'
          FROM RankedApartments
          WHERE rn = 1
          ORDER BY price_per_sqm ASC; \
          """

print("ЗАПРОС 2: Самое выгодное предложение (мин. цена за м²) в каждом районе")
print(pd.read_sql_query(query_2, conn).to_markdown(index=False))
print("-" * 60)


query_3 = """
          SELECT
              has_furniture AS 'Мебель',
              CASE
                  WHEN metro_distance_min <= 10 THEN 'До 10 мин'
                  ELSE 'Более 10 мин'
                  END AS 'Удаленность_от_метро',
              ROUND(AVG(price_rub), 0) AS 'Средняя_цена',
              COUNT(id) AS 'Кол-во'
          FROM apartments
          GROUP BY has_furniture,
                   CASE
                       WHEN metro_distance_min <= 10 THEN 'До 10 мин'
                       ELSE 'Более 10 мин'
                       END
          ORDER BY has_furniture, 'Удаленность_от_метро'; \
          """

print("ЗАПРОС 3: Влияние мебели и метро на среднюю цену")
print(pd.read_sql_query(query_3, conn).to_markdown(index=False))
print("-" * 60)


conn.close()
print("Анализ завершен! База данных 'apartments.db' создана.")