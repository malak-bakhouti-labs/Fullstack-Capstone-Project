import json
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.http import FileResponse, HttpResponse, JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_http_methods

@require_GET
def register_page(request):
    page = settings.BASE_DIR / 'frontend' / 'static' / 'react' / 'index.html'
    if not page.is_file():
        return HttpResponse('Build the React frontend with npm run build.', status=503)
    return FileResponse(page.open('rb'), content_type='text/html')

@require_http_methods(['GET', 'POST'])
@ensure_csrf_cookie
def register_user(request):
    if request.method == 'GET':
        return JsonResponse({'csrfToken': get_token(request)})
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            raise ValueError()
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({'message': 'Invalid JSON'}, status=400)
    username = data.get('username')
    first_name = data.get('firstName', data.get('first_name'))
    last_name = data.get('lastName', data.get('last_name'))
    email = data.get('email')
    password = data.get('password')
    if not all(isinstance(v, str) and v.strip() for v in [username, first_name, last_name, email, password]):
        return JsonResponse({'message': 'All five fields are required.'}, status=400)
    username, first_name, last_name, email = (v.strip() for v in [username, first_name, last_name, email])
    if len(password) > 128 or len(username) > 150 or len(first_name) > 150 or len(last_name) > 150 or len(email) > 254:
        return JsonResponse({'message': 'One or more fields are too long.'}, status=400)
    User = get_user_model()
    if User.objects.filter(username=username).exists() or User.objects.filter(email__iexact=email).exists():
        return JsonResponse({'message': 'Username or email is already registered.'}, status=400)
    user = User(username=username, first_name=first_name, last_name=last_name, email=User.objects.normalize_email(email))
    try:
        validate_email(email)
        validate_password(password, user)
        user.full_clean(exclude=['password'])
        user.set_password(password)
        with transaction.atomic():
            user.save()
    except ValidationError as exc:
        return JsonResponse({'message': ' '.join(exc.messages)}, status=400)
    except IntegrityError:
        return JsonResponse({'message': 'Username is already registered.'}, status=400)
    return JsonResponse({'userName': user.username, 'status': 'Registered'}, status=201)
