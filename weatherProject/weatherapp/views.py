from django.shortcuts import render
import requests
import datetime

def home(request):
    
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Delhi'

    API_KEY = "78be65f88d8e844a37a775b4b724e6f3"
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}'
    
    PARAMS = {'units': 'metric'}

    # Correct requests call
    data = requests.get(url, params=PARAMS).json()

    description = data['weather'][0]['description']
    icon = data['weather'][0]['icon']
    temp = data['main']['temp']

    # Correct date
    day = datetime.date.today()

    return render(request, 'index.html', {
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': day,
        'city': city,
    })
