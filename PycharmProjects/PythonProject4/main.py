import os
from datetime import datetime
from functools import wraps


# ============================================================
# ЗАДАНИЕ 1: Простой декоратор logger (пишет в main.log)
# ============================================================
def logger(old_function):
    """Декоратор для логирования вызовов функций в файл main.log"""

    @wraps(old_function)
    def new_function(*args, **kwargs):
        # Фиксируем дату и время вызова
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Вызываем оригинальную функцию и запоминаем результат
        result = old_function(*args, **kwargs)

        # Формируем строку лога
        log_message = (
            f"Дата и время вызова: {timestamp}\n"
            f"Имя функции: {old_function.__name__}\n"
            f"Аргументы: args={args}, kwargs={kwargs}\n"
            f"Возвращаемое значение: {result}\n"
            f"{'=' * 50}\n"
        )

        # Записываем в файл (режим 'a' — дозапись)
        with open('main.log', 'a', encoding='utf-8') as f:
            f.write(log_message)

        return result

    return new_function


# ============================================================
# ЗАДАНИЕ 2: Параметризованный декоратор logger (путь передаётся)
# ============================================================
def logger_param(path):
    """Параметризованный декоратор для логирования в указанный файл"""

    def __logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            result = old_function(*args, **kwargs)

            log_message = (
                f"Дата и время вызова: {timestamp}\n"
                f"Имя функции: {old_function.__name__}\n"
                f"Аргументы: args={args}, kwargs={kwargs}\n"
                f"Возвращаемое значение: {result}\n"
                f"{'=' * 50}\n"
            )

            with open(path, 'a', encoding='utf-8') as f:
                f.write(log_message)

            return result

        return new_function

    return __logger


# ============================================================
# ТЕСТЫ (копируем из задания без изменений)
# ============================================================
def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path, encoding='utf-8') as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger_param(path)
        def hello_world():
            return 'Hello World'

        @logger_param(path)
        def summator(a, b=0):
            return a + b

        @logger_param(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path, encoding='utf-8') as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'


# ============================================================
# ЗАДАНИЕ 3: Применение логгера к прошлому ДЗ
# ============================================================
# Применяем параметризованный декоратор к функциям из ДЗ по регулярным выражениям

@logger_param('phonebook_processing.log')
def normalize_names(row):
    """Нормализация ФИО (из ДЗ по регулярным выражениям)"""
    full_name = " ".join([row[0], row[1], row[2]]).strip()
    parts = full_name.split()
    row[0] = parts[0] if len(parts) > 0 else ""
    row[1] = parts[1] if len(parts) > 1 else ""
    row[2] = parts[2] if len(parts) > 2 else ""
    return row


@logger_param('phonebook_processing.log')
def normalize_phone(phone):
    """Нормализация телефона (из ДЗ по регулярным выражениям)"""
    import re
    if not phone:
        return ""
    clean = re.sub(r'[^\d\+доб]', '', phone)
    clean = re.sub(r'^8', '+7', clean)
    if clean.replace('доб', '').isdigit():
        clean = '+7' + clean
    ext_match = re.search(r'доб(\d+)', clean)
    extension = f" доб.{ext_match.group(1)}" if ext_match else ""
    main_part = re.sub(r'доб\d*', '', clean)
    digits = re.findall(r'\d', main_part)
    if len(digits) >= 10:
        d = digits[-10:]
        return f"+7({d[0]}{d[1]}{d[2]}){d[3]}{d[4]}{d[5]}-{d[6]}{d[7]}-{d[8]}{d[9]}" + extension
    return phone


# ============================================================
# ЗАПУСК
# ============================================================
if __name__ == '__main__':
    print("🧪 Запуск test_1 (простой декоратор)...")
    test_1()
    print("✅ test_1 пройден!\n")

    print("🧪 Запуск test_2 (параметризованный декоратор)...")
    test_2()
    print("✅ test_2 пройден!\n")

    print("🧪 Запуск задания 3 (применение к прошлому ДЗ)...")
    # Тестируем нормализацию ФИО
    test_row = ['ИвановИванИванович', '', '', 'ФНС', 'специалист', '+7 (495) 123-45-67', 'test@mail.ru']
    normalize_names(test_row)
    print(f"   ФИО после нормализации: {test_row[:3]}")

    # Тестируем нормализацию телефона
    phone = normalize_phone('8(495)123-45-67')
    print(f"   Телефон после нормализации: {phone}")
    print("✅ Задание 3 выполнено! Лог сохранён в phonebook_processing.log\n")

    print("🎉 Все задания выполнены успешно!")