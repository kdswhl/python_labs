
import requests
API_KEY = "f1ad55d351858304742119ca40cdb56c359ec39b3a92ec28ac6a58d653e96fad"

def get_disasters_by_country(country_code="USA", limit=3):
    url = "https://api.ambeedata.com/disasters/latest/by-country-code?countryCode=IND&limit=1&page=1"

    headers = {
        "x-api-key": API_KEY,
        "Accept": "application/json"
    }
    params = {
        "countryCode": country_code,
        "limit": limit
    }

    try:
        res = requests.get(url, headers=headers, params=params)
        data = res.json()

        if res.status_code != 200:
            print("Ошибка API:", data)
            return None

        return data.get("result", [])

    except requests.exceptions.RequestException as e:
        print("Ошибка запроса:", e)
        return None


def main():
    country = "USA"
    disasters = get_disasters_by_country(country, limit=5)

    if not disasters:
        print("Событий не найдено или ошибка API.")
        return

    print("\nПоследние природные катастрофы")
    for event in disasters:
        print("\nСобытие:")
        print(f"Тип: {event.get('event_type')}")
        print(f"Название: {event.get('event_name')}")
        print(f"Дата и время: {event.get('date')}")
        print(f"Местонахождение по широте: {event.get('lat')}")
        print(f"Местонахождение по долготе: {event.get('lng')}")

if __name__ == "__main__":
    main()