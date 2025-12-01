from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):
   
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'     

    # ---- Weather API Key ----
    WEATHER_API_KEY = "78be65f88d8e844a37a775b4b724e6f3"

    # ---- Google Search API Key & CX ----
    GOOGLE_API_KEY = "AIzaSyCqiTljbGrV59WXCZ0iNfdILNaWgd87_O0"
    SEARCH_ENGINE_ID = "51817349bc6a2473b"

    # ---- Weather API URL ----
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}'
    PARAMS = {'units': 'metric'}

    # ---- Google Image Search Query ----
    query = city + " 1920x1080"
    page = 1
    start = (page - 1) * 10 + 1
    searchType = 'image'

    city_url = (
        f"https://www.googleapis.com/customsearch/v1?"
        f"key={GOOGLE_API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}"
        f"&start={start}&searchType={searchType}&imgSize=xlarge"
    )

    # ---- Fetch City Image ----
    image_data = requests.get(city_url).json()
    search_items = image_data.get("items")

    try:
        image_url = search_items[1]['link']
    except:
        image_url = ""

    try:
        # ---- Fetch Weather Data ----
        data = requests.get(url, params=PARAMS).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })
    
    except KeyError:
        exception_occurred = True
        messages.error(request, 'Entered data is not available to API')

        day = datetime.date.today()

        return render(request, 'index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'indore',
            'exception_occurred': exception_occurred
        })
