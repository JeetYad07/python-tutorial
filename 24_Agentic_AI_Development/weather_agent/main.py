from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()

client = OpenAI()

def get_weather(city):
    url = f"https://wttr.in/%7Bcity%7D?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    return f"Something went wrong"

def main():
    user_query = input("> ")
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role":"user", "content":user_query}
        ]
    )

    print(f"Agent: {response.choices[0].message.content}") # Agent: I'm unable to provide real-time data, such as the current temperature in Bangalore. For the most accurate and up-to-date weather information, please check a weather website or app, such as the Weather Channel or AccuWeather.

main()
# print(get_weather("Banglore"))