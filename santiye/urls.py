from django.urls import path
from . import views


app_name = "santiye"


urlpatterns = [
    path("", views.home, name="home"),
    path("giris/", views.login_view, name="login"),
    path("cikis/", views.logout_view, name="logout"),
]

