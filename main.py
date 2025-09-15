from models import Weather

def main():
    weather = Weather(78, 62, "Cloudy")
    weather.print_weather()

if __name__ == "__main__":
    main()