from django.shortcuts import render


def home(request):
    return render(request, 'halaman/home.html')


def about(request):
    return render(request, 'halaman/about.html')


def contact(request):
    return render(request, 'halaman/contact.html')