from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
'''def index(request):
    return HttpResponse('text')'''

def home_page(request):
    return render(request, 'home.html')

def store_page(request):
    return render(request, 'store.html')

def user_profile(request, username):
    return HttpResponse(f'Привет, {username}!')

def calculate_sum(request, number1, number2):
    result = number1+number2
    return HttpResponse(f'Ответ: {result}.')

def hello_text(request, username, city):
    return HttpResponse(f'Привет, {username} из {city}!')

def what_number(request, number):
    if 0 == number%2:
        return HttpResponse(f'Чётное')
    else:
        return HttpResponse(f'Нечётное')

def height_text(request, text):
    return HttpResponse(f'Длина строки: {len(text)}')

def profile(request, username):
    return render(request, 'profile.html', {'username': username})

def numbers(request):
    context = {'x':7}
    return render(request, 'file.html', context)

def username(request):
    context = {'username':'Лиза'}
    return render(request, 'file_username.html', context)

def list(request):
    context = {'numbers_list':[1, 2, 3, 4, 5]}
    return render(request, 'list.html', context)

def link(request):
    context = {'is_logged_in': True}
    return render(request, 'enter_exit.html', context)

def x(request):
    context = {'x':12}
    return render(request, 'whichx.html', context)

def thermometer(request):
    context = {'temperature':-100}
    return render(request, 'temperature.html', context)