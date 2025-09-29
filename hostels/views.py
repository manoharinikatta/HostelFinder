from django.shortcuts import render
from .models import Hostel

def home(request):
    q = request.GET.get('q', '')
    if q:
        hostels = Hostel.objects.filter(city__icontains=q)
    else:
        hostels = Hostel.objects.all()
    return render(request, 'home.html', {'hostels': hostels})
