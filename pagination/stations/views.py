from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse
import csv


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице
    with open('data-398-2018-08-30.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        stations_list = list(reader)

    paginator = Paginator(stations_list, 10)
    page_number = request.GET.get('page', 1)
    page = paginator.page(page_number)

    context = {
        'bus_stations': page.object_list,
        'page': page,
    }
    return render(request, 'stations/index.html', context)
