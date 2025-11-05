from django.shortcuts import render

# Create your views here.


def acceuil(request):
    return render(request, "base.html")


def contact(request):
    return render(request, "pages/contact.html")


def apropos(request):
    return render(request, "pages/apropos.html")


def profile(request):
    context = {
        "profiles": [
            {
                "nom": "",
                "prenom": "Jean",
                "age": 22,
            },
            {
                "nom": "Ouedraogo",
                "prenom": "Yac",
                "age": 89,
            },
        ]
    }
    return render(request, "pages/profile.html", context)
