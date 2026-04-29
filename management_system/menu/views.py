from django.shortcuts import render
from django.http import HttpResponse
from management_system.settings import BASE_DIR
# Create your views here.
def index(request):
    return HttpResponse(f'hello world {BASE_DIR}')
