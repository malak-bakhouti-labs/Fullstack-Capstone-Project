from django.db import models
from django.conf import settings

class Dealer(models.Model):
    full_name = models.CharField(max_length=200)
    short_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, db_index=True)
    st = models.CharField(max_length=2)
    address = models.CharField(max_length=200)
    zip_code = models.CharField(max_length=10)
    def __str__(self):
        return self.full_name

class DealerReview(models.Model):
    dealer = models.ForeignKey(Dealer, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    name = models.CharField(max_length=150)
    review = models.TextField()
    purchase = models.BooleanField(default=False)
    purchase_date = models.DateField(null=True, blank=True)
    car_make = models.CharField(max_length=100, blank=True)
    car_model = models.CharField(max_length=100, blank=True)
    car_year = models.PositiveSmallIntegerField(null=True, blank=True)
    sentiment = models.CharField(max_length=20, default='neutral')
    def __str__(self):
        return f'{self.name} - {self.dealer.short_name}'


class CarMake(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    def __str__(self):
        return self.name

class CarModel(models.Model):
    car_make = models.ForeignKey(CarMake, related_name='car_models', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    year = models.PositiveSmallIntegerField()
    class Meta:
        constraints = [models.UniqueConstraint(fields=['car_make', 'name', 'year'], name='unique_car_model_year')]
    def __str__(self):
        return f'{self.car_make.name} {self.name} ({self.year})'
