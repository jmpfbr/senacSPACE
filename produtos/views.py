from django.shortcuts import render
from django.http import HttpResponse

def index(request):
   return render(request, 'produtos/produtos.html')