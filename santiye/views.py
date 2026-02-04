from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


def login_view(request):
    if request.user.is_authenticated:
        return redirect("santiye:home")

    if request.method == "POST":
        username = (request.POST.get("username") or "").strip()
        password = request.POST.get("password") or ""
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("santiye:home")
        messages.error(request, "Kullanıcı adı veya şifre hatalı.")

    return render(request, "santiye/login.html")


def logout_view(request):
    logout(request)
    return redirect("santiye:login")


@login_required
def home(request):
    # Kullanıcının yetkili olduğu şantiyeler (profil yoksa boş liste)
    santiyeler = []
    profile = getattr(request.user, "profile", None)
    if profile is not None:
        santiyeler = list(profile.santiyeler.filter(aktif=True).select_related("firma").order_by("firma__ad", "ad"))

    return render(
        request,
        "santiye/home.html",
        {
            "santiyeler": santiyeler,
        },
    )

