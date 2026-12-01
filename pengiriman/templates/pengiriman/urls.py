from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('lacak/', views.lacak_pengiriman, name='lacak'),
    path('tambah/', views.tambah_pengiriman, name='tambah'),
]
