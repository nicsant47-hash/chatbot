import requests 
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionInformaClima(Action):

    def name(self) -> Text:
        return "action_informa_clima"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        city = tracker.latest_message['text']

        weather_data = self.get_weather(city)

        print(f"City: {city}")
        print(f"Weather Data: {weather_data}")

        if weather_data:
            response = f"O clima na cidade de {city} está em: {weather_data['current']['temp_c']} °C."
        else:
            response = f"Desculpe, não consegui obter a situação do clima para a cidade de {city}."
        
        dispatcher.utter_message(text=response)
        return []
    
    @staticmethod
    def get_weather(city: Text) -> Dict[Text, Any]:
        # Consulta de API
        api_key = "4c75a55a02774f0cbbd233729261603"
        base_url = "http://api.weatherapi.com/v1/current.json"
        params = {
            "q": city,     # Cidade a ser consultada
            "aqi": "no",   # Nega infos de qualidade do ar
            "key": api_key # Chave de acesso
        }

        try:
            # Requisição GET para a API
            print(f"API Request URL: {base_url}?{params}")
            response = requests.get(base_url, params=params)
            response.raise_for_status()
            api_response = response.json() # Conversão da resposta para JSON
            print(f"API Response: {api_response}")
            return api_response
        except requests.exceptions.RequestException as e:
            print(f"API Request Error: {e}")
            return None