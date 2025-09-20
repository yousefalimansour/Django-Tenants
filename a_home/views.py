from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *

def home_view(request):
    item_list = Item.objects.order_by('-id')[:3]  
    context = {
        'item_list': item_list
    }
    return render(request, 'home.html', context)

def create_item(request):
    if request.POST:
        item_name = request.POST.get('name')
        item = Item(name=item_name)
        item.save()
        return HttpResponse(f'<li class="text-8xl font-thin">{item.name}</li>')
    else:
        return redirect('home')
