# Проект FitLife - MVP версия 1.0
ML_PER_L = 1000  # Перевод миллилитров на литры
RECCOM_MAINTAIN_WAT_BAL = 30  # Рекомендация для поддержания водного баланса
MAXIMUM_HEIGHT = 2.72
MINIMUM_HEIGHT = 0.546
MAXIMUM_WEIGHT = 645
MINIMUM_WEIGHT = 2.1
MAXIMUM_AGE = 122


def greeting():
    """Приветствие."""
    print("Доброго времени дня. Это FitLife Console bot MVP.")


def calculate_bmi(user_weight, user_height):
    """Вычисление индекса массы тела."""
    return (user_weight) / (user_height) ** 2


def calculate_water_needed(user_weight):
    """Вычисление объема воды для питья на день."""
    return user_weight * RECCOM_MAINTAIN_WAT_BAL / ML_PER_L


def validate_age(user_age):
    """Проверка возраста."""
    while True:
        try:
            if float(user_age) % 1 == 0:
                if 0 < int(user_age) < MAXIMUM_AGE:
                    break
                else:
                    user_age = input("Ваш возраст не может быть таким: ")
            else:
                user_age = input("Вы ввели нецелое число: ")
        except ValueError:
            user_age = input("Вы ввели не цифры: ")


def validate_get_float_weight(user_weight):
    """Проверка веса."""
    while True:
        try:
            if MINIMUM_WEIGHT < float(user_weight) < MAXIMUM_WEIGHT:
                return user_weight
                break
            else:
                user_weight = input("Ваш вес не может быть таким: ")
        except ValueError:
            user_weight = input("Вы ввели не цифры. Попробуйте еще раз: ")


def validate_get_float_height(user_height):
    """Проверка роста."""
    while True:
        try:
            if MINIMUM_HEIGHT < float(user_height) < MAXIMUM_HEIGHT:
                return user_height
                break
            else:
                user_height = input("Ваш рост не может быть таким: ")
        except ValueError:
            user_height = input("Вы ввели не цифры. Попробуйте еще раз: ")


greeting()
user_name = input("Напишите ваше имя: ")
user_age = input("Напишите ваш возраст цифрами: ")
validate_age(user_age)
user_weight = input("Напишите ваш вес в кг: ")
user_weight = float(validate_get_float_weight(user_weight))
user_height = input("Напишите ваш рост в метрах, например 1.75: ")
user_height = float(validate_get_float_height(user_height))
bmi = calculate_bmi(user_weight, user_height)
water_needed = calculate_water_needed(user_weight)
print(f"""
Отчет для пользователя: {user_name}, ({user_age} г.)
Твой Индекс Массы Тела: {bmi:.1f}
Рекомендуемая норма воды: {water_needed:.2f}л. в день

Расчет окончен. Будьте здоровы!)
""")
