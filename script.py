import requests

try:
    count = int(input("Скільки фактів хочеш отримати? "))

    print(f"\nОсь {count} фактів:\n")

    for i in range(count):
        response = requests.get(
            "https://uselessfacts.jsph.pl/api/v2/facts/random",
            timeout=5
        )

        if response.status_code == 200:
            data = response.json()
            print(f"{i+1}. {data['text']}\n")
        else:
            print(f"{i+1}. Помилка {response.status_code}")

except ValueError:
    print("Введи число.")

except Exception as e:
    print("Помилка:", e)
