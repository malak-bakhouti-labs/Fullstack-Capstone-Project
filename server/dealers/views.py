from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Dealer, DealerReview

def serialize_review(item):
    return {
        'id': item.id,
        'dealership': item.dealer_id,
        'name': item.name,
        'review': item.review,
        'purchase': item.purchase,
        'purchase_date': item.purchase_date.isoformat() if item.purchase_date else None,
        'car_make': item.car_make,
        'car_model': item.car_model,
        'car_year': item.car_year,
        'sentiment': item.sentiment,
    }

@require_GET
def get_dealer_reviews(request, dealer_id):
    if not Dealer.objects.filter(pk=dealer_id).exists():
        return JsonResponse({'status': 404, 'message': 'Dealership not found', 'reviews': []}, status=404)
    reviews = DealerReview.objects.filter(dealer_id=dealer_id).order_by('id')
    return JsonResponse({'status': 200, 'reviews': [serialize_review(item) for item in reviews]})


from django.db.models import Q

def serialize_dealer(dealer):
    return {
        'id': dealer.id,
        'full_name': dealer.full_name,
        'short_name': dealer.short_name,
        'city': dealer.city,
        'state': dealer.state,
        'st': dealer.st,
        'address': dealer.address,
        'zip': dealer.zip_code,
    }

@require_GET
def get_all_dealers(request):
    dealers = Dealer.objects.all().order_by('id')
    return JsonResponse({'status': 200, 'dealers': [serialize_dealer(d) for d in dealers]})

@require_GET
def get_dealer_by_id(request, dealer_id):
    dealer = Dealer.objects.filter(pk=dealer_id).first()
    if dealer is None:
        return JsonResponse({'status': 404, 'message': 'Dealership not found'}, status=404)
    return JsonResponse({'status': 200, 'dealer': serialize_dealer(dealer)})

@require_GET
def get_dealers_by_state(request, state):
    dealers = Dealer.objects.filter(Q(state__iexact=state) | Q(st__iexact=state)).order_by('id')
    return JsonResponse({'status': 200, 'dealers': [serialize_dealer(d) for d in dealers]})


from .models import CarMake, CarModel

@require_GET
def get_carmakes(request):
    makes = CarMake.objects.order_by('id')
    return JsonResponse({'status': 200, 'makes': [{'id': m.id, 'name': m.name} for m in makes]})

@require_GET
def get_cars(request):
    cars = CarModel.objects.select_related('car_make').order_by('id')
    return JsonResponse({'status': 200, 'cars': [{'id': c.id, 'CarMake': c.car_make.name, 'CarModel': c.name, 'type': c.type, 'year': c.year} for c in cars]})


from .sentiment import analyze_sentiment

@require_GET
def analyze_review(request, text):
    try:
        return JsonResponse(analyze_sentiment(text))
    except ValueError as exc:
        return JsonResponse({'error': str(exc)}, status=400)
