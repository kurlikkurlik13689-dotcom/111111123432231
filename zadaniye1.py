import datetime

# Свадебный/электронный шрифт для цифр (высота 5 строк)
# Каждая цифра представлена списком из 5 строк-строк шириной в 3-4 символа
DIGITS = {
    '0': [" *** ", "*   *", "*   *", "*   *", " *** "],
    '1': ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
    '2': [" *** ", "*   *", "  ** ", " *   ", "*****"],
    '3': [" *** ", "    *", "  ** ", "    *", " *** "],
    '4': ["   * ", "  ** ", " * * ", "*****", "   * "],
    '5': ["*****", "*    ", " *** ", "    *", " *** "],
    '6': [" *** ", "*    ", "**** ", "*   *", " *** "],
    '7': ["*****", "    *", "   * ", "  *  ", "  *  "],
    '8': [" *** ", "*   *", " *** ", "*   *", " *** "],
    '9': [" *** ", "*   *", " ****", "    *", " *** "],
    ' ': ["     ", "     ", "     ", "     ", "     "]  # Пробел-разделитель
}

def get_day_of_week(birth_date):
    """Определяет день недели для заданной даты."""
    days = [
        "Понедельник", "Вторник", "Среда", 
        "Четверг", "Пятница", "Суббота", "Воскресенье"
    ]
    return days[birth_date.weekday()]

def is_leap_year(year):
    """Определяет, является ли год високосным."""
    # Год високосный, если он делится на 4 и (не делится на 100 или делится на 400)
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return "Да"
    return "Нет"

def calculate_age(birth_date):
    """Вычисляет текущий возраст пользователя."""
    today = datetime.date.today()
    # Вычитаем 1, если текущий день в году меньше дня рождения
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

def print_styled_date(date_str):
    """Выводит строку с датой в виде электронного табло из звёздочек."""
    # Подготавливаем списки строк для каждого символа в строке даты
    lines = ["" for _ in range(5)]
    
    for char in date_str:
        if char in DIGITS:
            digit_lines = DIGITS[char]
        else:
            digit_lines = DIGITS[' '] # Для точек или пробелов используем пустоту
            
        for i in range(5):
            lines[i] += digit_lines[i] + "  " # Добавляем отступ между цифрами

    print("\nЭлектронное табло:")
    for line in lines:
        print(line)

def main():
    print("--- Программа стилистического преобразования чисел ---")
    
    # 1. Запрос данных у пользователя
    try:
        day = int(input("Введите день рождения (дд): "))
        month = int(input("Введите месяц рождения (мм): "))
        year = int(input("Введите год рождения (гггг): "))
        
        birth_date = datetime.date(year, month, day)
    except ValueError:
        print("Ошибка: введены некорректные данные или такой даты не существует.")
        return

    # 2. Определение дня недели
    day_of_week = get_day_of_week(birth_date)
    
    # 3. Определение високосного года
    leap = is_leap_year(year)
    
    # 4. Расчет возраста
    age = calculate_age(birth_date)

    # Вывод аналитики
    print("\n--- Результаты анализа ---")
    print(f"День недели: {day_of_week}")
    print(f"Високосный год: {leap}")
    print(f"Полных лет: {age}")
    
    # 5. Стилизованный вывод даты в формате дд мм гггг
    formatted_date = f"{day:02d} {month:02d} {year:04d}"
    print_styled_date(formatted_date)

if __name__ == "__main__":
    main()
