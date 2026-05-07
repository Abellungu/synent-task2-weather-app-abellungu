import requests

API_KEY = "c5982bf94ca59304e5d7622249904055"

print("=== Weather App ===")

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

data = response.json()

if response.status_code == 200:
    temperature = data["main"]["temp"]
    weather = data["weather"][0]["description"]

    print(f"\nWeather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Condition: {weather}")

else:
    print("City not found or error fetching weather.")
