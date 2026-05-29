from django.shortcuts import render


def landing(request):
    return render(request, 'landing.html', {'brand': 'APP 1'})
