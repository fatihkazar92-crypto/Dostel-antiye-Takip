from django.db import models
from django.conf import settings

class Firma(models.Model):
    ad = models.CharField("Firma Adı", max_length=200)
    vergi_no = models.CharField("Vergi No", max_length=50, blank=True)
    adres = models.TextField("Adres", blank=True)

    class Meta:
        verbose_name = "Firma"
        verbose_name_plural = "Firmalar"

    def __str__(self):
        return self.ad

class Santiye(models.Model):
    firma = models.ForeignKey(Firma, on_delete=models.CASCADE, verbose_name="Firma")
    ad = models.CharField("Şantiye Adı", max_length=200)
    adres = models.TextField("Şantiye Adresi")
    idare = models.CharField("İdare", max_length=200, blank=True)
    ihale_no = models.CharField("İhale No", max_length=100, blank=True)
    aktif = models.BooleanField("Aktif", default=True)

    class Meta:
        verbose_name = "Şantiye"
        verbose_name_plural = "Şantiyeler"

    def __str__(self):
        return f"{self.ad} ({self.firma.ad})"

class Mahal(models.Model):
    santiye = models.ForeignKey(Santiye, on_delete=models.CASCADE, verbose_name="Şantiye")
    ad = models.CharField("Mahal", max_length=200)

    class Meta:
        verbose_name = "Mahal"
        verbose_name_plural = "Mahaller"

    def __str__(self):
        return f"{self.ad} - {self.santiye.ad}"

class Tasaron(models.Model):
    ad = models.CharField("Taşeron Firma", max_length=200)
    telefon = models.CharField("Telefon", max_length=50, blank=True)
    notlar = models.TextField("Not", blank=True)

    class Meta:
        verbose_name = "Alt Yüklenici"
        verbose_name_plural = "Alt Yükleniciler"

    def __str__(self):
        return self.ad

class IsKalemi(models.Model):
    kod = models.CharField("Kod", max_length=50, blank=True)
    ad = models.CharField("İş Kalemi", max_length=200)
    birim = models.CharField("Birim", max_length=20, default="adet")

    class Meta:
        verbose_name = "Çalışma Öğesi"
        verbose_name_plural = "Çalışma Öğeleri"

    def __str__(self):
        return f"{self.kod} {self.ad}".strip()

class GunlukRapor(models.Model):
    santiye = models.ForeignKey(Santiye, on_delete=models.CASCADE, verbose_name="Şantiye")
    tarih = models.DateField("Tarih")
    hava = models.CharField("Hava Durumu", max_length=100, blank=True)
    aciklama = models.TextField("Açıklama", blank=True)

    class Meta:
        verbose_name = "Günlük Rapor"
        verbose_name_plural = "Günlük Raporlar"
        unique_together = ("santiye", "tarih")

    def __str__(self):
        return f"{self.santiye.ad} - {self.tarih}"

class UretimGirisi(models.Model):
    rapor = models.ForeignKey(GunlukRapor, on_delete=models.CASCADE, verbose_name="Günlük Rapor")
    mahal = models.ForeignKey(Mahal, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Mahal")
    is_kalemi = models.ForeignKey(IsKalemi, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="İş Kalemi")
    miktar = models.DecimalField("Miktar", max_digits=12, decimal_places=2, default=0)
    notlar = models.TextField("Not", blank=True)

    class Meta:
        verbose_name = "Üretim Girişi"
        verbose_name_plural = "Üretim Girişleri"

class IsGucuGirisi(models.Model):
    rapor = models.ForeignKey(GunlukRapor, on_delete=models.CASCADE, verbose_name="Günlük Rapor")
    aciklama = models.CharField("Açıklama", max_length=200)
    kisi_sayisi = models.PositiveIntegerField("Kişi Sayısı", default=0)
    saat = models.DecimalField("Saat", max_digits=6, decimal_places=2, default=0)

    class Meta:
        verbose_name = "İş Gücü Girişi"
        verbose_name_plural = "İş Gücü Girişleri"

class Fotograf(models.Model):
    rapor = models.ForeignKey(GunlukRapor, on_delete=models.CASCADE, verbose_name="Günlük Rapor")
    baslik = models.CharField("Başlık", max_length=200, blank=True)
    resim = models.ImageField("Fotoğraf", upload_to="fotograflar/")
    aciklama = models.TextField("Açıklama", blank=True)

    class Meta:
        verbose_name = "Fotoğraf"
        verbose_name_plural = "Fotoğraflar"

class Gider(models.Model):
    rapor = models.ForeignKey(GunlukRapor, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Günlük Rapor")
    santiye = models.ForeignKey(Santiye, on_delete=models.CASCADE, verbose_name="Şantiye")
    tarih = models.DateField("Tarih")
    aciklama = models.CharField("Açıklama", max_length=250)
    tutar = models.DecimalField("Tutar", max_digits=12, decimal_places=2)
    fis = models.ImageField("Fiş (Opsiyonel)", upload_to="fisler/", blank=True, null=True)

    class Meta:
        verbose_name = "Gider"
        verbose_name_plural = "Giderler"


class UserProfile(models.Model):
    """
    Kullanıcıların mobil arayüzde hangi şantiyelere erişebileceğini belirler.
    Admin paneli bu profili yönetebilir.
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    santiyeler = models.ManyToManyField(Santiye, blank=True, related_name="yetkili_kullanicilar")

    class Meta:
        verbose_name = "Kullanıcı Profili"
        verbose_name_plural = "Kullanıcı Profilleri"

    def __str__(self):
        return f"Profil: {self.user.username}"
