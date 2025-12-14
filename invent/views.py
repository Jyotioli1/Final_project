from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index_page(request):
    return render(request, 'index.html')


def invent_dashboard(request):
    return render(request, 'administrator.html')




