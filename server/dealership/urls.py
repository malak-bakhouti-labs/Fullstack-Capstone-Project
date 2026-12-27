from dealers.portal import dealer_list, dealer_detail, add_review, PortalLogin, PortalLogout
from django.contrib import admin
from django.http import HttpResponse, JsonResponse
from django.urls import path

def home(request):
    return HttpResponse('<h1>Cars Dealership</h1><p>Full-stack capstone project.</p>')

def health(request):
    return JsonResponse({'status': 'ok'})

urlpatterns = [
    path('', dealer_list, name='home'),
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

from dealers.views import get_all_dealers, get_dealer_by_id, get_dealers_by_state

urlpatterns += [
    path('djangoapp/get_dealers', get_all_dealers, name='get_all_dealers'),
    path('djangoapp/dealer/<int:dealer_id>', get_dealer_by_id, name='get_dealer_by_id'),
    path('djangoapp/get_dealers/<str:state>', get_dealers_by_state, name='get_dealers_by_state'),
]

from dealers.views import get_carmakes, get_cars
urlpatterns += [
    path('djangoapp/get_carmakes', get_carmakes, name='get_carmakes'),
    path('djangoapp/get_cars', get_cars, name='get_cars'),
]

from dealers.views import analyze_review
urlpatterns += [path('djangoapp/analyze_review/<path:text>', analyze_review, name='analyze_review')]

urlpatterns += [
    path('login/', PortalLogin.as_view(), name='portal_login'),
    path('logout/', PortalLogout.as_view(), name='portal_logout'),
    path('dealers/<int:dealer_id>/', dealer_detail, name='dealer_detail'),
    path('dealers/<int:dealer_id>/review/', add_review, name='add_review'),
]
