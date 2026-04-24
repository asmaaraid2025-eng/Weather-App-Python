import requests

# Place your API key here
APPID = ''

print("--- Welcome to the World Weather program ---")
print("If you want to leave, write 'exit' or 'خروج' ")

while True:
    print("\n" + "=" * 40)
    city_input = input("Enter the city (example: Mukalla,YE): ").strip()

    if city_input.lower() in ['exit', 'خروج', 'quit']:
        print("Thank you for using the program. Goodbye!")
        break

    if not city_input:
        print("Please write the name of the city.")
        continue

    params = {
        'q': city_input,
        'appid': APPID,
        'units': 'metric',
        'lang': 'ar'
    }
    url = 'https://api.openweathermap.org/data/2.5/weather'

    try:
        response = requests.get(url, params=params)

        if response.status_code == 401:
            print("Invalid API key error! Please check your key.")
            break
        elif response.status_code == 404:
            print(f"The city '{city_input}' was not found. Please check the spelling.")
            continue

        response.raise_for_status()
        data = response.json()

        name = data['name']
        desc = data['weather'][0]['description']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        print(f"📍 City: {name}")
        print(f"☁️ Condition: {desc}")
        print(f"🌡️ Temperature: {temp} °C")
        print(f"💧 Humidity: {humidity}%")
        print(f"💨 Wind Speed: {wind_speed} m/s")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")