from django.contrib import admin
from .models import Dealer, DealerReview

@admin.register(Dealer)
class DealerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'city', 'state')
    list_filter = ('state',)
    search_fields = ('full_name', 'city')

@admin.register(DealerReview)
class DealerReviewAdmin(admin.ModelAdmin):
    list_display = ('dealer', 'name', 'purchase', 'sentiment')
    list_filter = ('purchase', 'sentiment')
    search_fields = ('name', 'review')

from .models import CarMake, CarModel
admin.site.register(CarMake)
admin.site.register(CarModel)
