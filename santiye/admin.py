from django.contrib import admin
from .models import (
    Firma, Santiye, Mahal, Tasaron, IsKalemi,
    GunlukRapor, UretimGirisi, IsGucuGirisi, Fotograf, Gider, UserProfile
)
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

@admin.register(Firma)
class FirmaAdmin(admin.ModelAdmin):
    search_fields = ("ad", "vergi_no")
    list_display = ("ad", "vergi_no")

@admin.register(Santiye)
class SantiyeAdmin(admin.ModelAdmin):
    list_display = ("ad", "firma", "aktif")
    list_filter = ("aktif", "firma")
    search_fields = ("ad", "adres", "idare", "ihale_no")

@admin.register(Mahal)
class MahalAdmin(admin.ModelAdmin):
    list_display = ("ad", "santiye")
    list_filter = ("santiye",)
    search_fields = ("ad",)

@admin.register(Tasaron)
class TasaronAdmin(admin.ModelAdmin):
    search_fields = ("ad", "telefon")
    list_display = ("ad", "telefon")

@admin.register(IsKalemi)
class IsKalemiAdmin(admin.ModelAdmin):
    search_fields = ("kod", "ad", "birim")
    list_display = ("kod", "ad", "birim")

class UretimInline(admin.TabularInline):
    model = UretimGirisi
    extra = 0

class IsGucuInline(admin.TabularInline):
    model = IsGucuGirisi
    extra = 0

class FotografInline(admin.TabularInline):
    model = Fotograf
    extra = 0

@admin.register(GunlukRapor)
class GunlukRaporAdmin(admin.ModelAdmin):
    list_display = ("santiye", "tarih")
    list_filter = ("santiye", "tarih")
    date_hierarchy = "tarih"
    inlines = [UretimInline, IsGucuInline, FotografInline]

@admin.register(Gider)
class GiderAdmin(admin.ModelAdmin):
    list_display = ("santiye", "tarih", "aciklama", "tutar")
    list_filter = ("santiye", "tarih")
    search_fields = ("aciklama",)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user",)
    search_fields = ("user__username", "user__email")
    filter_horizontal = ("santiyeler",)


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    extra = 0


User = get_user_model()

try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    inlines = [UserProfileInline]
