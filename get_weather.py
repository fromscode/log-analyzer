from langchain.tools import tool

from json import JSONEncoder

import requests

from dotenv import dotenv_values

weather_api_key = dotenv_values()['weather_api_key']

@tool
def get_weather(place:str, days: int = 0):
    """
        Get the weather for a particular place and a particular day
        Args:
            place (str): the place for which weather is to be found
            days (int): the number of days in the future whose weather is to be found, if today's weather is needed then pass 0, for tommorrow pass 1, and so on
    """
    
    result = requests.get(f"""https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{place}?unitGroup=us&elements=datetime,feelslike,offset,precip,precipprob,severerisk,sunriseEpoch,sunsetEpoch,temp,tempmax,tempmin,uvindex,visibility,windspeed&key={weather_api_key}&contentType=json""")
    
    obj = result.json()['days'][days]
    return JSONEncoder().encode(obj)
    
    
    
if __name__ == "__main__":
    print(get_weather("Rome"))
    