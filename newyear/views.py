from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

# Create your views here.
def index(request):
    now = datetime.now()
    context = {
        "now": 1
    }
    return render(request, "newyear/index.html", context)