from django.shortcuts import render,redirect,get_object_or_404
from .forms import XodimForms
from. models import Xodim
from django.db.models import Avg,Count,Max,Min 

# Create your views here.

def index(request):
    xodimlar = Xodim.objects.all()
    return render(request,'core/index.html',{'xodimlar':xodimlar})

def create(request):
    form = XodimForms()
    if request.method == "POST":
        form = XodimForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    return render(request,'core/create.html',{'form':form})


def search(request):
    pos = request.GET.get('position')
    max = request.GET.get('max')
    min = request.GET.get('min')
    city = request.GET.get('city')

    params = {
        "max":max,
        "min":min,
        "pos":pos,
        "city":city
    }

    if not pos and not max and not min and not city:
        return render(request,'core/search.html',{'xodimlar':[]}) 
    
    xodimlar = Xodim.objects.all()

    if pos:
        xodimlar = xodimlar.filter(position__contains = pos)

    if max:
        xodimlar = xodimlar.filter(salary__lt = max)

    if min:
        xodimlar = xodimlar.filter(salary__gt = min)

    if city:
        xodimlar = xodimlar.filter(city__contains = city)
    
    return render(request,'core/search.html',{'xodimlar':xodimlar,'params':params})

def stats(request):
    ortacha_maosh = Xodim.objects.aggregate(Avg('salary'))['salary__avg']
    soni = Xodim.objects.aggregate(Count('id'))['id__count']
    max_maosh = Xodim.objects.aggregate(Max('salary'))['salary__max']
    min_maosh = Xodim.objects.aggregate(Min('salary'))['salary__min']

    stat = {
        "avg":ortacha_maosh,
        "soni":soni,
        "max":max_maosh,
        "min":min_maosh
    }
    return render(request,"core/stats.html",{'stats':stat})



def xodim(request,xodim_id):
    xodim = get_object_or_404(Xodim,pk = xodim_id)
    return render(request,'core/xodim.html',{'xodim':xodim})

def edit(request,xodim_id):
    xodim = get_object_or_404(Xodim,pk = xodim_id)

    if request.method == 'POST':
        form = XodimForms(request.POST,instance=xodim)
        if form.is_valid():
            form.save()
    return render(request,'core/edit.html',{'form':form})

def delete(request,xodim_id):
    xodim = get_object_or_404(Xodim,pk = xodim_id)
    if request.method=="POST":
        xodim.delete()
        return redirect('index')
    return render(request, 'core/delete.html', {'xodim': xodim})

