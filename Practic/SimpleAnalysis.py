import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Генерация исходных данных

np.random.seed(42)

numbers = np.random.randint(-10000, 10001, 1000)

series = pd.Series(numbers)

# Расчёт статистических характеристик

min_value = min(series)
max_value = max(series)
sum_value = sum(series)

duplicates_count = series.duplicated().sum()

mean_value = sum_value / len(series)

variance = sum((x - mean_value) ** 2 for x in series) / len(series)

std_deviation = math.sqrt(variance)

# Вывод результатов

print("Результаты анализа данных")
print("-" * 50)

print(f"Количество элементов: {len(series)}")
print(f"Минимальное значение: {min_value}")
print(f"Максимальное значение: {max_value}")
print(f"Сумма значений: {sum_value}")
print(f"Количество повторяющихся значений: {duplicates_count}")
print(f"Среднеквадратическое отклонение: {std_deviation:.2f}")

# Создание DataFrame

df = pd.DataFrame({
    'Исходные данные': series
})

df['Сортировка по возрастанию'] = sorted(series)
df['Сортировка по убыванию'] = sorted(series, reverse=True)

print("\nПервые 10 строк DataFrame:")
print(df.head(10))

# Линейный график исходных данных

plt.figure(figsize=(12, 6))
plt.plot(series)

plt.title('Линейный график исходных данных')
plt.xlabel('Номер элемента')
plt.ylabel('Значение')

plt.grid(True)
plt.show()

# Гистограмма с округлением до сотен

rounded_series = series.apply(lambda x: round(x / 100) * 100)

plt.figure(figsize=(12, 6))
plt.hist(rounded_series, bins=30)

plt.title('Гистограмма данных (округление до сотен)')
plt.xlabel('Значение')
plt.ylabel('Частота')

plt.grid(True)
plt.show()

# График отсортированных данных

plt.figure(figsize=(12, 6))

plt.plot(
    df['Сортировка по возрастанию'],
    label='По возрастанию'
)

plt.plot(
    df['Сортировка по убыванию'],
    label='По убыванию'
)

plt.title('Сравнение отсортированных данных')
plt.xlabel('Номер элемента')
plt.ylabel('Значение')

plt.legend()
plt.grid(True)

plt.show()