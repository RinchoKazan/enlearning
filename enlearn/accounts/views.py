from django.contrib.auth.decorators import login_required
from django.shortcuts import render

# Create your views here.
def start_view(request):
    return render(request, 'accounts/base.html')

@login_required
def profile(request):
    return render(request, 'accounts/profile.html')

