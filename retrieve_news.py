import requests
import os
from dotenv import load_dotenv

load_dotenv()

def my_custom_function():
    url = "https://api.worldnewsapi.com/retrieve-news?ids=2352,2354"
    api_key = os.getenv("WORLD_NEWS_API_KEY")

    headers = {
        'x-api-key': api_key
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        return f"Error: {response.status_code}"

if __name__ == "__main__":
    print(my_custom_function())