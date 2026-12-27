import json

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods, require_POST


@require_http_methods(['GET', 'POST'])
@ensure_csrf_cookie
def login_user(request):
    if request.method == 'GET':
        return JsonResponse({
            'csrfToken': get_token(request),
            'authenticated': request.user.is_authenticated,
            'userName': request.user.get_username() if request.user.is_authenticated else '',
        })
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'status': 'Invalid JSON'}, status=400)
    if not isinstance(data, dict):
        return JsonResponse({'status': 'Invalid JSON'}, status=400)
    username = data.get('username', data.get('userName'))
    password = data.get('password')
    if not isinstance(username, str) or not isinstance(password, str) or not username or not password:
        return JsonResponse({'status': 'Username and password required'}, status=400)
    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse({'status': 'Invalid credentials'}, status=401)
    login(request, user)
    return JsonResponse({'userName': user.get_username(), 'status': 'Authenticated'})


@require_POST
def logout_user(request):
    logout(request)
    return JsonResponse({'userName': '', 'status': 'Logged out'})
