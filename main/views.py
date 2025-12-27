from re import search

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from .models import *
from .forms import *

def sth_view(request):
    return HttpResponse(
        "Bu test uchun de!"
    )

def home_view(request):
    return render(request, 'Sth.html')

def muallifs_view(request):
    muallifs = Muallif.objects.all()



    search = request.GET.get('search')
    if search:
        muallifs = muallifs.filter(name__contains=search)

    muallif_form = MuallifForm()

    if request.method == 'POST':
        form_data = MuallifForm(request.POST)
        if form_data.is_valid():
            data = form_data.cleaned_data
            Muallif.objects.create(
                name =  data["name"],
                gender = data['gender'],
                birthdate = data['birthdate'],
                books_quantity = data['books_quantity'],
                alive = data['alive']
            )
        return redirect('/muallifs')


    context = {
        'muallifs': muallifs,
        'form': muallif_form,
    }
    return render(request, 'muallifs.html', context=context)

def muallif_update(request, muallif_id):

    if request.method == "POST":
        muallif = get_object_or_404(Muallif, id=muallif_id)
        Muallif.objects.filter(id=muallif_id).update(
            name = request.POST.get("name"),
            gender = request.POST.get("gender"),
            birthdate = request.POST.get("birthdate"),
            book_quantity = request.POST.get("book_quantity"),
            alive = request.POST.get("alive")
        )
        return redirect(f'/muallifs/{muallif_id}')

def kitoblar_update(request, kitob_id):
    kitob = get_object_or_404(Kitob, id=kitob_id)

    if request.method == "POST":
        kitob.name = request.POST.get('name')
        kitob.genre = request.POST.get('genre')
        kitob.page = int(request.POST.get('page'))
        kitob.author_id = request.POST.get('author')

        kitob.save()

    return redirect(f'/kitob/{kitob_id}')


def muallif_delete(request, muallif_id):
    muallif = Muallif.objects.get(id=muallif_id)
    muallif.delete()
    return redirect('/muallifs/')

def muallif_view(request, muallif_id):
    muallif = Muallif.objects.get(id=muallif_id)
    context = {
        'muallif': muallif,
    }
    return render(request, 'muallif.html', context=context)

def kitob_view(request):
    kitob = Kitob.objects.all()
    muallifs=Muallif.objects.all()

    if request.method == "POST":
        author_id = request.POST.get("muallif")
        muallif = get_object_or_404(Muallif,id=author_id)

        Kitob.objects.create(
            name = request.POST.get("nom"),
            genre = request.POST.get("janr"),
            page = request.POST.get("sahifa"),
            author = muallif
        )



    search = request.GET.get('search')
    if search:
        kitob = kitob.filter(name__contains=search)

    context = {
        'kitob' : kitob,
        "muallifs":muallifs
    }

    return render(request, 'kitoblar.html', context=context)

def kitoblik_view(request, kitob_id):
    kitob = Kitob.objects.get(id=kitob_id)
    context = {
        'kitob': kitob,
    }
    return render(request, 'kitoblik.html', context)

def record_view(request):
    record = Record.objects.all()

    if request.method == "POST":
        form = RecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/records')
    else:
        form = RecordForm()

    context = {
        'record': record,
        'form': form,
    }
    return render(request, 'record.html', context)


def record_delete_view(request, record_id):
    record = Record.objects.get(id=record_id)
    record.delete()
    return redirect('/records/')


def recordlik_view(request, record_id):
    record = Record.objects.get(id=record_id)
    context = {
        'record': record,
    }
    return render(request, 'recordlik.html', context)

def tirik_view(request):
    muallif = Muallif.objects.filter(alive=True)
    context = {
        'muallif': muallif
    }
    return render(request, 'tirik.html', context)

def top3_sahifa(request):
    kitoblar = Kitob.objects.order_by('-page')[:3]
    context = {
        'kitoblar': kitoblar
    }
    return render(request, "top3_kitoblar.html", context)

def top3_muallif(request):
    mualliflar = Muallif.objects.order_by('-books_quantity')[:3]
    context = {
        'mualliflar': mualliflar
    }
    return render(request, 'top3_mualliflar.html', context)

def tirik_muallif_kitoblari_view(request):
        kitoblar = Kitob.objects.filter(author__alive=True)
        context = {
            "kitoblar": kitoblar
        }
        return render(request, 'tirik_muallif_kitoblari.html', context)

def badiiy_kitoblar(request):
    kitoblar = Kitob.objects.filter(genre='badiiy')
    context = {
        "kitoblar": kitoblar
    }
    return render(request, 'badiiy_kitoblar.html', context)

def minus_on_kitob(request):
    kitoblar = Kitob.objects.filter(author__books_quantity__lt=10)
    context = {
        'kitoblar': kitoblar
    }
    return render(request, 'kam_kitobli_mualliflar.html', context)

def talabalar(request):
    talabalar = Talaba.objects.all()
    context = {
        'talabalar': talabalar,
    }
    return render(request, 'talabalar.html', context)

def talaba(request, talaba_id):
    talaba = Talaba.objects.get(id=talaba_id)
    context = {
        'talaba': talaba
    }
    return render(request, 'talaba.html', context)

def talaba_delete(request, talaba_id):
    talaba = Talaba.objects.get(id=talaba_id)
    talaba.delete()
    return redirect('/talaba/')

