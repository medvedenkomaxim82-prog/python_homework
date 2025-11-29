from collections import Counter

text = input("Введіть рядок: ")

# Видаляємо пробіли
filtered = text.replace(" ", "")

# Рахуємо частоти символів
counter = Counter(filtered)

# Топ 3 символи
top3 = counter.most_common(3)

print("Три найпоширеніші символи:")
for char, count in top3:
    print(f"'{char}' — {count} раз(и)")
