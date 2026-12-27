from django.contrib import admin
from django.http import HttpResponse, JsonResponse
from django.urls import path

def home(request):
    return HttpResponse('<h1>Cars Dealership</h1><p>Full-stack capstone project.</p>')

def health(request):
    return JsonResponse({'status': 'ok'})

urlpatterns = [
    path('', home, name='home'),
    path('health/', health, name='health'),
    path('admin/', admin.site.urls),
]
