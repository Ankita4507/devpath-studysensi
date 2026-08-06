from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import CropListing
from .forms import CustomUserCreationForm, CropListingForm

def home_view(request):
    query = request.GET.get('q', '')
    listings = CropListing.objects.all()
    
    if query:
        listings = listings.filter(
            Q(title__icontains=query) |
            Q(location__icontains=query) |
            Q(category__icontains=query)
        )
        
    context = {
        'listings': listings,
        'query': query,
    }
    return render(request, 'core/home.html', context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
        
    return render(request, 'core/register.html', {'form': form})


@login_required
def add_crop_view(request):
    if request.method == 'POST':
        form = CropListingForm(request.POST, request.FILES)
        if form.is_valid():
            crop = form.save(commit=False)
            crop.farmer = request.user
            crop.save()
            return redirect('home')
    else:
        form = CropListingForm()
        
    return render(request, 'core/add_crop.html', {'form': form})
