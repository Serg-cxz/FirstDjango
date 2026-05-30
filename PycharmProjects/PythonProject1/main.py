import requests
from bs4 import BeautifulSoup
import datetime

# Ключевые слова для поиска (убрал лишний пробел после 'дизайн')
KEYWORDS = ['дизайн', 'фото', 'web', 'python']


def main():
    url = 'https://habr.com/ru/all/'

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f'❌ Ошибка: {response.status_code}')
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article', class_='tm-articles-list__item')

    print(f'🔍 Всего статей на странице: {len(articles)}\n')

    found_count = 0

    # 🔄 Проходим по ВСЕМ статьям
    for article in articles:
        # Извлекаем заголовок и ссылку
        title_tag = article.find('a', class_='tm-title__link')
        if not title_tag:
            continue  # Пропускаем, если не нашли заголовок

        title_text = title_tag.text.strip()
        link = title_tag.get('href')

        # Извлекаем дату
        time_tag = article.find('time')
        date = time_tag.get('datetime') if time_tag else 'Дата не найдена'

        # Извлекаем текст превью
        preview_div = article.find('div', class_='article-formatted-body')
        preview_text = preview_div.text.strip() if preview_div else ''

        # 🔑 Проверяем наличие ключевых слов (в заголовке + превью)
        full_text = f"{title_text} {preview_text}".lower()
        found_keywords = [kw for kw in KEYWORDS if kw.lower() in full_text]

        # ✅ Если нашли ключевое слово — выводим статью в нужном формате
        if found_keywords:
            found_count += 1
            # Формируем полную ссылку
            full_link = f"https://habr.com{link}" if not link.startswith('http') else link
            print(f"{date} – {title_text} – {full_link}")

    print(f"\n🎯 Найдено статей с ключевыми словами: {found_count}")


if __name__ == '__main__':
    main()