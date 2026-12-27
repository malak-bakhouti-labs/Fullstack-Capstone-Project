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
