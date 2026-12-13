# Проект FitLife - MVP версия 1.0


# Собираем данные с помощь ввода пользователя

user_name = input("Как вас зовут?: ")

# узнаем возраст пользователя
while True:
    try:
        user_age = int(input("Сколько вам лет?: "))
        break
    except ValueError:
        print("Возраст нужно ввести целым числом. Попробуйте ещё раз.")

# Узнаем вес пользователя
while True:
    try:
        user_weight = float(input("Введите ваш вес в килограммах: "))
        break
    except ValueError:
        print("Вес нужно ввести числом (например 70.5). Попробуйте ещё раз.")

# Узнаем рост пользователя
while True:
    try:
        user_height = float(input(
            "Введите ваш рост в метрах, используя точку (пример - 1.75): "
        ))
        break
    except ValueError:
        print("Рост нужно ввести числом (например 1.75). Попробуйте ещё раз.")

# Рассчитываем ИМТ
bmi = round(user_weight / (user_height ** 2), 1)

# Рассчитываем норму воды в день
WATER_ML_PER_KG = 30  # 30 мл воды на 1 кг веса в сутки
ML_PER_LITER = 1000  # 1000 мл в 1 литре

water_needed = round(user_weight * WATER_ML_PER_KG / ML_PER_LITER, 3)

# Выводим данные расчетов
print(
    f"{user_name}, ваш расчет готов\n\n"
    f"возраст: {user_age}\n"
    f"ваш ИМТ (индекс массы тела) равен {bmi}\n"
    f"ваша норма воды в день это {water_needed} л",
)
print("Расчет окончен. вперёд в здоровую жизнь вместе с fitlife!")
