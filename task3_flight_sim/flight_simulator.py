destination = input("Введіть напрямок польоту: ")
passengers = int(input("Введіть кількість пасажирів: "))
fuel = float(input("Введіть кількість палива (галони): "))
fuel_price_per_gallon = float(input("Вартість палива за галон: "))
ticket_price = float(input("Вартість одного квитка: "))

# Вартість палива
fuel_cost = fuel * fuel_price_per_gallon

# Тривалість польоту
distance = 1000  # миль
flight_duration_hours = distance / 500
flight_duration_minutes = flight_duration_hours * 60

# Фінанси
income = passengers * ticket_price
expenses = fuel_cost
profit = income - expenses

print("\nІнформація про політ:")
print("Напрямок:", destination)
print("Пасажирів:", passengers)
print("Паливо:", fuel, "галонів")
print("Тривалість польоту:", round(flight_duration_minutes, 2), "хвилин")
print("Вартість палива:", fuel_cost)
print("Дохід:", income)
print("Витрати:", expenses)
print("Прибуток:", profit)
