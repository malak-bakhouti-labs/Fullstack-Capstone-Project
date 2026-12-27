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

from .auth_views import login_user, logout_user

urlpatterns += [
    path('djangoapp/login', login_user, name='login_user'),
    path('djangoapp/logout', logout_user, name='logout_user'),
]

from .register_views import register_page, register_user

urlpatterns += [
    path('register/', register_page, name='register_page'),
    path('djangoapp/register', register_user, name='register_user'),
]

from dealers.views import get_dealer_reviews

urlpatterns += [
    path('djangoapp/reviews/<int:dealer_id>', get_dealer_reviews, name='get_dealer_reviews'),
]
