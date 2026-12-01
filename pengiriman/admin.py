from django.contrib import admin
from .models import Pengiriman


@admin.register(Pengiriman)
class PengirimanAdmin(admin.ModelAdmin):
    list_display = (
        'nomor_resi',
        'nama_pengirim',
        'nama_penerima',
        'nama_barang',
        'tanggal_pengiriman',
        'status',
    )

    search_fields = (
        'nomor_resi',
        'nama_pengirim',
        'nama_penerima',
    )

    list_filter = ('status', 'tanggal_pengiriman')
