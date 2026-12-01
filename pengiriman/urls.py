from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('lacak/', views.lacak_pengiriman, name='lacak'),
    path('tambah/', views.tambah_pengiriman, name='tambah'),
    path('edit/<int:id>/', views.edit_pengiriman, name='edit'),
    path('hapus/<int:id>/', views.hapus_pengiriman, name='hapus'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='pengiriman/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
]