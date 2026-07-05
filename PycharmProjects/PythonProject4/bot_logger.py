import os
from datetime import datetime
from functools import wraps

# === Импортируем наш параметризованный декоратор из задания 2 ===
# (если файлы в одной папке)
from main import logger_param


# === Функции-заглушки из твоего Telegram-бота ===

@logger_param('bot.log')
def get_db_connection():
    """Подключение к БД (заглушка)"""
    return "connection_object"


@logger_param('bot.log')
def add_word_to_db(user_id, word, translation):
    """Добавление слова в БД"""
    # Здесь был бы реальный SQL-запрос
    return f"Слово '{word}' добавлено для пользователя {user_id}"


@logger_param('bot.log')
def get_random_word_for_quiz(user_id):
    """Получение случайного слова для викторины"""
    return {"word": "apple", "translation": "яблоко"}


@logger_param('bot.log')
def delete_word(user_id, word):
    """Удаление слова из БД"""
    return f"Слово '{word}' удалено пользователем {user_id}"


@logger_param('bot.log')
def get_user_stats(user_id):
    """Получение статистики пользователя"""
    return {"learned": 42, "correct": 38, "accuracy": 90.5}


@logger_param('bot.log')
def save_quiz_result(user_id, word, is_correct):
    """Сохранение результата викторины"""
    status = "верно" if is_correct else "неверно"
    return f"Результат: {status} (слово: {word})"


# === Имитация работы бота ===

def simulate_bot_work():
    """Имитируем работу бота в течение 'сессии'"""
    print("🤖 Запуск симуляции работы бота...\n")

    # Пользователь начинает работу
    conn = get_db_connection()

    # Добавляет слова
    add_word_to_db(12345, "hello", "привет")
    add_word_to_db(12345, "world", "мир")
    add_word_to_db(12345, "python", "питон")

    # Проходит викторину
    word = get_random_word_for_quiz(12345)
    save_quiz_result(12345, word["word"], True)

    # Смотрит статистику
    stats = get_user_stats(12345)
    print(f"📊 Статистика: {stats}\n")

    # Удаляет слово
    delete_word(12345, "world")

    print("✅ Симуляция завершена. Лог записан в bot.log")


if __name__ == '__main__':
    # Удаляем старый лог, чтобы было чисто
    if os.path.exists('bot.log'):
        os.remove('bot.log')

    simulate_bot_work()