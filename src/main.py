import requests

URL = "https://api.github.com/repos/asterisk/asterisk/releases"


def main():
    print("Релизы проекта Asterisk c: ",URL)
    response = requests.get(
        URL,
        params={"per_page": 5},
        headers={"Accept": "application/vnd.github+json", "User-Agent": "vpa02-homework"},
        timeout=15,
    )
    print("URL:", response.url)
    print("Статус-код:", response.status_code)

    if response.status_code != 200:
        print("Сервер ответил ошибкой:", response.text[:200])
        return

    releases = response.json()
    latest = releases[0]
    print("Последний выпуск Asterisk:", latest["tag_name"])
    print("Дата публикации:", latest["published_at"][:10])
    print("Страница выпуска:", latest["html_url"])
    print()
    print("Пять последних выпусков:")
    for item in releases:
        print(" -", item["tag_name"], item["published_at"][:10])


if __name__ == "__main__":
    main()
