from django import forms
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_GET, require_http_methods
from .models import Dealer, DealerReview, CarModel
from .sentiment import analyze_sentiment

class PortalLogin(LoginView):
    template_name = 'dealers/login.html'
    next_page = reverse_lazy('home')

class PortalLogout(LogoutView):
    next_page = reverse_lazy('home')

@require_GET
def dealer_list(request):
    states = Dealer.objects.order_by('state').values_list('state', flat=True).distinct()
    selected = request.GET.get('state', '')
    dealers = Dealer.objects.order_by('id')
    if selected:
        dealers = dealers.filter(state=selected)
    return render(request, 'dealers/list.html', {'dealers': dealers, 'states': states, 'selected': selected})

@require_GET
def dealer_detail(request, dealer_id):
    dealer = get_object_or_404(Dealer, pk=dealer_id)
    return render(request, 'dealers/detail.html', {'dealer': dealer, 'reviews': dealer.reviews.order_by('-id')})

class ReviewForm(forms.Form):
    review = forms.CharField(label='Your review', max_length=4000, widget=forms.Textarea(attrs={'rows': 5, 'placeholder': 'Tell us about your experience'}))
    purchase = forms.BooleanField(label='I purchased a vehicle', required=False)
    vehicle = forms.ModelChoiceField(label='Vehicle', queryset=CarModel.objects.select_related('car_make').order_by('car_make__name', 'name'), required=False, empty_label='Select make and model')
    purchase_date = forms.DateField(label='Purchase date', required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    def clean(self):
        data = super().clean()
        if data.get('purchase') and (not data.get('vehicle') or not data.get('purchase_date')):
            raise forms.ValidationError('Choose a vehicle and purchase date for a purchase review.')
        return data

@login_required(login_url='portal_login')
@require_http_methods(['GET', 'POST'])
def add_review(request, dealer_id):
    dealer = get_object_or_404(Dealer, pk=dealer_id)
    form = ReviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        car = data['vehicle'] if data['purchase'] else None
        DealerReview.objects.create(dealer=dealer, user=request.user, name=request.user.get_full_name() or request.user.get_username(), review=data['review'], purchase=data['purchase'], purchase_date=data['purchase_date'] if car else None, car_make=car.car_make.name if car else '', car_model=car.name if car else '', car_year=car.year if car else None, sentiment=analyze_sentiment(data['review'])['sentiment'])
        return redirect('dealer_detail', dealer_id=dealer.id)
    return render(request, 'dealers/review.html', {'dealer': dealer, 'form': form})

