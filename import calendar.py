import calendar
from datetime import date


number = {
    '0': [
        "***",
        "* *",
        "* *",
        "* *",
        "***"
    ],
    '1': [
        " * ",
        "** ",
        " * ",
        " * ",
        "***"
    ],
    '2': [
        "***",
        "  *",
        "***",
        "*  ",
        "***"
    ],
    '3': [
        "***",
        "  *",
        "***",
        "  *",
        "***"
    ],
    '4': [
        "* *",
        "* *",
        "***",
        "  *",
        "  *"
    ],
    '5': [
        "***",
        "*  ",
        "***",
        "  *",
        "***"
    ],
    '6': [
        "***",
        "*  ",
        "***",
        "* *",
        "***"
    ],
    '7': [
        "***",
        "  *",
        "  *",
        "  *",
        "  *"
    ],
    '8': [
        "***",
        "* *",
        "***",
        "* *",
        "***"
    ],
    '9': [
        "***",
        "* *",
        "***",
        "  *",
        "***"
    ],
    ' ': [
        "   ",
        "   ",
        "   ",
        "   ",
        "   "
    ]
}


def day_of_week(birth_date: date) -> str:
    days = [
        "Понедельник", "Вторник", "Среда", 
        "Четверг", "Пятница", "Суббота", "Воскресенье"
    ]
    return days[birth_date.weekday()]


def leap_year(year: int) -> bool:
    return calendar.isleap(year)


def age(bd: date) -> int:
    today = date.today()
    bd_today = (today.month, today.day) >= (bd.month, bd.day)
    age = today.year - bd.year - (0 if bd_today else 1)
    return age


def print_digital_date(day: int, month: int, year: int) -> None:
    formatted_date_str = f"{day:02d} {month:02d} {year:04d}"
    
    print("\nДата рождения на электронном табло:")
    for row in range(5):
        line = []
        for char in formatted_date_str:
            digit_pattern = number.get(char, number[' '])
            line.append(digit_pattern[row])
        print("  ".join(line))



def main():
    print("=== Программа обработки даты рождения ===")
    
    try:
        day = int(input("Введите день рождения (1-31): "))
        month = int(input("Введите месяц рождения (1-12): "))
        year = int(input("Введите год рождения (например, 1995): "))
        
        birth_date = date(year, month, day)
        
    except ValueError:
        print("\n Ошибка: Введена некорректная дата! Проверьте правильность значений.")
        return

    day_name = day_of_week(birth_date)
    leap_status = "високосным" if leap_year(year) else "невисокосным"
    age_number = age(birth_date)
    print("\n--- Результаты анализа ---")
    print(f"• День недели: {day_name}")
    print(f"• Год {year} был {leap_status}.")
    print(f"• Ваш возраст: {age_number} лет (года)")
    print_digital_date(day, month, year)


if __name__ == "__main__":
    main()