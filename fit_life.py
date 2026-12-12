# Проект FitLife - MVP версия 1.0
ML_PER_L = 1000  # Перевод миллилитров на литры
RECCOM_MAINTAIN_WAT_BAL = 30  # Рекомендация для поддержания водного баланса
# 1. Знакомство
print("Доброго времени дня. Это FitLife Console bot MVP.")
user_name = input("Напишите ваше имя: ")
user_age = input("Напишите ваш возраст: ")
# 2. Сбор данных
user_weight = float(input("Напишите ваш вес в кг: "))
user_height = float(input("Напишите ваш рост в метрах, например 1.75: "))
# 3. Логика расчетов
# Подсчет индекса массы тела
bmi = (user_weight) / (user_height) ** 2
# Подсчет воды
water_needed = user_weight * RECCOM_MAINTAIN_WAT_BAL / ML_PER_L
# 4. Вывод результата
print(
    f"Отчет для пользователя: {user_name}, ({int(user_age)} г.)\n"
    f"Твой Индекс Массы Тела: {bmi:.1f}\n"
    f"Рекомендуемая норма воды: {water_needed:.2f}л. в день\n"
    f"\n"
    f"Расчет окончен. Будьте здоровы!)"
)
