from django.db import models


class Pengiriman(models.Model):

    STATUS_CHOICES = [
        ('Diproses', 'Diproses'),
        ('Dikirim', 'Dikirim'),
        ('Selesai', 'Selesai'),
    ]

    nomor_resi = models.CharField(
        max_length=30,
        unique=True
    )

    nama_pengirim = models.CharField(max_length=100)

    nama_penerima = models.CharField(max_length=100)

    alamat_tujuan = models.TextField()

    nama_barang = models.CharField(max_length=150)

    tanggal_pengiriman = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Diproses'
    )

    def __str__(self):
        return self.nomor_resi
