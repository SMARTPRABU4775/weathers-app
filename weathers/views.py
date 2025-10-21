from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Weather_table
import requests

API_KEY = '282ae6cbb5a158d6445dee1fcfce39cd'  # Replace with your OpenWeatherMap API key

def delete_weather(request, city_id):  # <--- add city_id here
    city = Weather_table.objects.get(id=city_id)
    city.delete()
    return redirect('index') 

def index(request):
    if request.method == "POST":
        city = request.POST.get('city')
        if city:
            url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
            response = requests.get(url).json()
            
            if response.get('main'):
                temperature = response['main']['temp']
                description = response['weather'][0]['description']
                
                # Save to database
                Weather_table.objects.create(city_name=city, temperature=temperature, description=description)

    weathers = Weather_table.objects.all()
    return render(request, 'index.html', {'weathers': weathers})

def main(request):
    return render(request, 'main.html')






