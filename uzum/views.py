from django.shortcuts import render, get_object_or_404
from .models import Mahsulot, Main_banner
def base(request):
    return render(request, "base.html")

def home(request):
    mahsulotlar = Mahsulot.objects.all()
    main_banner = Main_banner.objects.all()
    return render(request, "home.html", 
        {"mahsulotlar": mahsulotlar,
         "main_banner": main_banner,
        }
    )


def nav(request):
    return render(request, "nav.html")


def sotuvchi_bolish(request):
    return render(request, "sotuvchi_bolish.html")

def topshirsh_punkiti(request):
    return render(request, "topshirish_punkiti.html")


def savol_javob(request):
    return render(request, "savol.html")

def footer(request):
    return render(request, "foter.html")


def sotuvchi_login(request):
    return render(request, "sotuvchi_login.html")


def buyurtmalar(request):
    return render(request, "buyurtmalar.html")



def mahsulot_detail(request, id):
    mahsulotlar = get_object_or_404(Mahsulot, id=id)
    return render(request, "detail.html", {"mahsulotlar": mahsulotlar})


def Motherboard(request):
    return render(request, "motherboard.html")


def ContactUs(request):
    return render(request, "contact.html")

def topshirish_punkitini(request):
    return render(request, "topshirish.html")


def location(request):
    return render(request, "location.html")


def filtered(request):
    
    tur = request.GET.get("turi")

    if tur:
        mahsulotlar = Mahsulot.objects.filter(turi__turi=tur)
    else:
        mahsulotlar = Mahsulot.objects.none() 
        
    rang = request.GET.get("rangi") 

    


    return render(request, "filtered.html", {"mahsulotlar": mahsulotlar, "tur": tur})
   
   
   
   
def splash(request):
    return render(request, "splash.html")