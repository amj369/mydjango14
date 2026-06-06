from django.shortcuts import render
from django.http import HttpResponse
from . import models

def we(request):
    aiia = models.Art.objects.all().order_by('date')
    print("jy", aiia.count())
    args = {'aiia':aiia}
    return render(request, 'biya/a.html',args)
def we1(request,slug):
    return HttpResponse(slug)