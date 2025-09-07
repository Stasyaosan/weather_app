from dotenv import load_dotenv
import os
import requests

load_dotenv()


class API:
    API_KEY = os.getenv('API_KEY')
    URL = 'http://api.openweathermap.org/data/2.5/weather'

    def get_weather(self, city):
        params = {
            'q': city,
            'appid': self.API_KEY,
            'units': 'metric',
            'lang': 'ru'
        }

        try:
            response = requests.get(self.URL, params=params)
            data = response.json()
            if response.status_code == 200:
                return data
            return 1
        except:
            return 2
