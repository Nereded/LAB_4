import random
from datetime import datetime, timedelta

nouns = ["кот", "дом", "стол", "город", "река", "солнце", "ветер", "книга", "цветок", "друг"]
verbs = ["бежит", "видит", "знает", "любит", "пишет", "читает", "слушает", "строит", "ищет", "помнит"]
adjectives = ["красивый", "быстрый", "умный", "добрый", "яркий", "тихий", "сильный", "свежий", "главный", "простой"]
places = ["утром", "вечером", "зимой", "летом", "в парке", "дома", "на работе", "в школе", "в пути", "в небе"]

def random_date():
    start = datetime(2000, 1, 1)
    end = datetime(2022, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    date = start + timedelta(days=random_days)
    return date.strftime("%d.%m.%Y")

def random_fio():
    surnames = ["Иванов", "Петров", "Сидоров", "Кузнецов", "Смирнов", "Попов", "Васильев", "Морозов", "Новиков", "Федоров"]
    names = ["Алексей", "Дмитрий", "Сергей", "Андрей", "Максим", "Артем", "Иван", "Кирилл", "Михаил", "Егор"]
    patronymics = ["Александрович", "Дмитриевич", "Сергеевич", "Андреевич", "Максимович", "Артемович", "Иванович", "Кириллович", "Михайлович", "Егорович"]
    return f"{random.choice(surnames)} {random.choice(names)} {random.choice(patronymics)}"

def random_description():
    return (f"{random.choice(nouns)} {random.choice(verbs)} {random.choice(adjectives)}, {random.choice(adjectives)},"
            f" {random.choice(places)}")

def generate_input(filename, lines_count=1000000):
    with open(filename, 'w', encoding='utf-8') as f:
        for _ in range(lines_count):
            date = random_date()
            fio = random_fio()
            number = random.randint(1, 1_000_000)
            description = random_description()
            f.write(f"{date}\t{fio}\t{number}\t{description}\n")

if __name__ == "__main__":
    generate_input("input.txt")