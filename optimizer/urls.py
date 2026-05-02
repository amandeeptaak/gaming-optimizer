from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('download-batch/', views.download_batch, name='download_batch'),
]
