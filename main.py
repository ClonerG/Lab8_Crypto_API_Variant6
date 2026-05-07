import requests
import re


def main():
    print("--- Пошук інформації про криптовалюту ---")
    # 1. Програма повинна приймати з клавіатури валютний код
    crypto_id = input(
        "Введіть валютний код криптовалюти (англійською, наприклад bitcoin, ethereum, litecoin): ").strip().lower()

    if not crypto_id:
        print("Помилка: Код криптовалюти не може бути порожнім.")
        return

    # 2. Змінна має зробити API динамічним
    url = f"https://api.coingecko.com/api/v3/coins/{crypto_id}"

    try:
        # Виконання GET запиту
        response = requests.get(url)

        # Перевірка статусу відповіді
        if response.status_code == 200:
            # 3. Програма повинна парсувати потрібні елементи з JSON файлу в об'єкт
            data = response.json()

            name = data.get('name', 'Невідомо')
            symbol = data.get('symbol', 'Невідомо').upper()

            # Опис криптовалют в цьому API знаходиться у вкладеному словнику (беремо англійську версію)
            description_raw = data.get('description', {}).get('en', 'Опис відсутній.')

            # Очищаємо опис від можливих HTML-тегів (CoinGecko часто їх повертає)
            description = re.sub('<[^<]+>', '', description_raw)
            # Обрізаємо опис, якщо він занадто довгий, щоб консоль виглядала охайно
            if len(description) > 250:
                description = description[:247] + "..."
            elif not description:
                description = "Опис відсутній."

            # 4. Дані з об'єкта вивести в консоль
            print("\n--- Результати запиту ---")
            print(f"Назва криптовалюти: {name}")
            print(f"Символ:             {symbol}")
            print(f"Опис:               {description}")

        elif response.status_code == 404:
            print("\nПомилка: Криптовалюту з таким кодом не знайдено. Спробуйте ще раз.")
        else:
            print(f"\nПомилка сервера. Код статусу: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"\nПомилка з'єднання з API: {e}")
    except Exception as e:
        print(f"\nВиникла непередбачувана помилка: {e}")


if __name__ == "__main__":
    main()