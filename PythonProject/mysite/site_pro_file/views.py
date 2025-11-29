from django.shortcuts import  render
from django.http import HttpResponse
from datetime import  datetime
current_hour = datetime.now().hour

# Create your views here.
def pro_file(request):
    current_hour = datetime.now().hour
    if current_hour < 5 or current_hour > 23:
        greeting = '~good night~'
    elif current_hour > 16 or current_hour < 22:
        greeting = '~good evening~'
    elif current_hour > 5 or current_hour < 12:
        greeting = '~good morning~'
    elif current_hour > 12 or current_hour < 16:
        greeting = '~good day~'
    context = {
        'username': 'Лизы',
        'age': 14,
        'bio': 'родилась, пожила и ушла.',
        'emotion': 'загрузка...',
        'status': 'постоянно спит, ест, халтурит.',
        'greeting': greeting,
    }
    return render(request, 'pro_file.html', context)