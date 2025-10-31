people = {
    "Афанасенко": {"ім'я": "Віктор", "зріст": 180, "стать": "чоловік"},
    "Бардакова": {"ім'я": "Надія", "зріст": 165, "стать": "жінка"},
    "Білошапка": {"ім'я": "Максим", "зріст": 175, "стать": "чоловік"},
    "Бобро": {"ім'я": "Мар'яна", "зріст": 170, "стать": "жінка"},
    "Бруяка": {"ім'я": "Віталій", "зріст": 185, "стать": "чоловік"},
    "Помощнікова": {"ім'я": "Наталія", "зріст": 160, "стать": "жінка"},
    "Сердюк": {"ім'я": "Максим", "зріст": 186, "стать": "чоловік"},
    "Таратун": {"ім'я": "Поліна", "зріст": 168, "стать": "жінка"},
    "Трапезніков": {"ім'я": "Максим", "зріст": 178, "стать": "чоловік"},
    "Токар": {"ім'я": "Діана", "зріст": 166, "стать": "жінка"}
}

def show_all(data):
    if not data:
        print("Словник порожній")
    else:
        for surname, info in data.items():
            print(f"{surname}: {info['ім\'я']}, {info['зріст']} см, {info['стать']}")


def add_person(data):
    try:
        surname = input("Введіть прізвище: ").strip()
        if surname in data:
            raise KeyError("Такий запис уже існує")

        name = input("Введіть ім'я: ").strip()
        height = int(input("Введіть зріст: "))
        gender = input("Введіть стать: ").strip().lower()

        if gender not in ["чоловік", "жінка"]:
            raise ValueError("Стать повинна бути 'чоловік' або 'жінка'")

        if height <= 0:
            raise ValueError("Зріст повинен бути додатним числом")

        data[surname] = {"ім'я": name, "зріст": height, "стать": gender}
        print("Запис успішно додано")

    except ValueError as ve:
        print("Помилка:", ve)
    except KeyError as ke:
        print("Помилка:", ke)


def delete_person(data):
    try:
        surname = input("Введіть прізвище для видалення: ").strip()
        if surname not in data:
            raise KeyError("Такого запису немає у словнику")
        del data[surname]
        print("Запис успішно видалено")
    except KeyError as ke:
        print("Помилка:", ke)


def show_sorted(data):
    if not data:
        print("Словник порожній")
    else:
        for surname in sorted(data.keys()):
            info = data[surname]
            print(f"{surname}: {info['ім\'я']}, {info['зріст']} см, {info['стать']}")


def average_male_height(data):
    males = [info["зріст"] for info in data.values() if info["стать"] == "чоловік"]
    if males:
        avg = sum(males) / len(males)
        print(f"Середній зріст чоловіків: {avg:.2f} см")
    else:
        print("У словнику немає чоловіків.")


def main():
    while True:
        print("\nМЕНЮ")
        print("1. Вивести всі значення словника")
        print("2. Додати новий запис")
        print("3. Видалити запис")
        print("4. Переглянути словник за відсортованими ключами")
        print("5. Знайти середній зріст чоловіків")
        print("0. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            show_all(people)
        elif choice == "2":
            add_person(people)
        elif choice == "3":
            delete_person(people)
        elif choice == "4":
            show_sorted(people)
        elif choice == "5":
            average_male_height(people)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір, спробуйте ще раз!")

main()
