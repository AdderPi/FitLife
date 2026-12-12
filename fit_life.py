# Проект FitLife - MVP версия 1.0


# Собираем данные с помощь ввода пользователя
user_name = str(input("Как вас зовут?: "))
user_age = int(input("Сколько вам лет?: "))
user_weight = float(input("Введите ваш вес в киллограмах: "))
user_height = float(input("Введите ваш рост в метрах используя точку (пример - 1.75): "))

# Рассчитываем формулые bmi и нормы воды с помощью вводных пользователя
bmi = round(user_weight / (user_height ** 2), 1)
water_needed = round(user_weight * 30)

# Выводим данные расчетов 
print(f"{user_name}, ваш расчет готов\n\nвозраст:{user_age}\nваш ИМТ(индекс массы тела) равен {bmi}\nваша норма воды в день это {water_needed} мл")
print("Расчет окончен. вперёд в здоровую жизнь вместе с fit life!")