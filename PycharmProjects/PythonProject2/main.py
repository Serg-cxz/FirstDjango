import csv
import re
from pprint import pprint


def normalize_names(row):
    """
    Собирает ФИО из первых трёх колонок, разбивает по пробелам
    и распределяет обратно: Фамилия, Имя, Отчество.
    """
    # Склеиваем первые 3 колонки в одну строку
    full_name = " ".join([row[0], row[1], row[2]]).strip()
    # Разбиваем по пробелам
    parts = full_name.split()

    # Распределяем по колонкам, добивая пустыми строками, если частей меньше 3
    row[0] = parts[0] if len(parts) > 0 else ""
    row[1] = parts[1] if len(parts) > 1 else ""
    row[2] = parts[2] if len(parts) > 2 else ""
    return row


def normalize_phone(phone):
    """
    Приводит телефон к формату +7(999)999-99-99 или +7(999)999-99-99 доб.9999
    """
    if not phone:
        return ""

    # Оставляем только цифры, + и слово "доб"
    clean = re.sub(r'[^\d\+доб]', '', phone)

    # Меняем 8 в начале на +7
    clean = re.sub(r'^8', '+7', clean)

    # Если номер состоит только из цифр и не начинается с +7, добавляем +7
    if clean.replace('доб', '').isdigit():
        clean = '+7' + clean

    # Выделяем добавочный номер
    ext_match = re.search(r'доб(\d+)', clean)
    extension = f" доб.{ext_match.group(1)}" if ext_match else ""

    # Убираем "доб..." из основной части для форматирования
    main_part = re.sub(r'доб\d*', '', clean)

    # Извлекаем все цифры
    digits = re.findall(r'\d', main_part)

    # Берем последние 10 цифр (на случай мусора в начале) и форматируем
    if len(digits) >= 10:
        d = digits[-10:]
        return f"+7({d[0]}{d[1]}{d[2]}){d[3]}{d[4]}{d[5]}-{d[6]}{d[7]}-{d[8]}{d[9]}" + extension

    return phone  # Если не удалось распарсить, возвращаем как есть


def main():
    # 1. Читаем исходный файл
    with open("phonebook_raw.csv", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)

    header = contacts_list[0]
    data = contacts_list[1:]

    # 2. Нормализация ФИО и Телефонов
    for row in data:
        normalize_names(row)
        if len(row) > 5:
            row[5] = normalize_phone(row[5])

    # 3. Объединение дублей (группировка по Фамилии + Имени)
    contacts_dict = {}
    for row in data:
        # Ключ: (фамилия, имя) в нижнем регистре
        key = (row[0].lower(), row[1].lower())

        if key not in contacts_dict:
            contacts_dict[key] = row
        else:
            # Если запись уже есть, дополняем пустые поля данными из текущей строки
            existing = contacts_dict[key]
            for i in range(len(row)):
                if not existing[i] and row[i]:
                    existing[i] = row[i]

    # Собираем итоговый список: заголовок + уникальные записи
    final_list = [header] + list(contacts_dict.values())

    # Вывод для проверки
    print("✅ Очищенные данные (первые 5 строк):")
    pprint(final_list[:6])
    print(f"\n Всего уникальных записей: {len(final_list) - 1}")

    # 4. Сохранение в новый файл
    with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
        writer = csv.writer(f, delimiter=',')
        writer.writerows(final_list)

    print("💾 Результат сохранён в phonebook.csv")


if __name__ == '__main__':
    main()