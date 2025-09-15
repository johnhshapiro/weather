class Weather:
    def __init__(self, high_temp: int, low_temp: int, description: str):
        self.high_temp = high_temp
        self.low_temp = low_temp
        self.description = description

    def print_weather(self):
        print(f"High - {self.high_temp}, Low - {self.low_temp}, Condition - {self.description}")