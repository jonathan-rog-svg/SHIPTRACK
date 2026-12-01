from django.shortcuts import render, redirect
from .models import Pengiriman


def dashboard(request):
    total_pengiriman = Pengiriman.objects.count()

    total_diproses = Pengiriman.objects.filter(
        status='Diproses'
    ).count()

    total_dikirim = Pengiriman.objects.filter(
        status='Dikirim'
    ).count()

    total_selesai = Pengiriman.objects.filter(
        status='Selesai'
    ).count()

    data_pengiriman = Pengiriman.objects.all().order_by('-id')

    context = {
        'total_pengiriman': total_pengiriman,
        'total_diproses': total_diproses,
        'total_dikirim': total_dikirim,
        'total_selesai': total_selesai,
        'data_pengiriman': data_pengiriman,
    }

    return render(request, 'pengiriman/dashboard.html', context)


def lacak_pengiriman(request):
    nomor_resi = request.GET.get('nomor_resi', '')
    hasil = None
    pesan = ''

    if nomor_resi:
        try:
            hasil = Pengiriman.objects.get(
                nomor_resi=nomor_resi.strip()
            )
        except Pengiriman.DoesNotExist:
            pesan = 'Nomor resi tidak ditemukan.'

    context = {
        'hasil': hasil,
        'pesan': pesan,
        'nomor_resi': nomor_resi,
    }

    return render(request, 'pengiriman/lacak.html', context)


def tambah_pengiriman(request):
    pesan = ''

    if request.method == 'POST':
        nomor_resi = request.POST.get('nomor_resi', '').strip()

        if Pengiriman.objects.filter(nomor_resi=nomor_resi).exists():
            pesan = 'Nomor resi sudah digunakan.'
        else:
            Pengiriman.objects.create(
                nomor_resi=nomor_resi,
                nama_pengirim=request.POST.get('nama_pengirim', '').strip(),
                nama_penerima=request.POST.get('nama_penerima', '').strip(),
                alamat_tujuan=request.POST.get('alamat_tujuan', '').strip(),
                nama_barang=request.POST.get('nama_barang', '').strip(),
            )
            return redirect('dashboard')

    return render(request, 'pengiriman/tambah.html', {
        'pesan': pesan
    })


