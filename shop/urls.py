from django.urls import path
from . import views


urlpatterns = [
    path('', views.list_product, name='list_product'),
    path('product/<int:pk>/', views.detail_product, name='detail_product'),
    path('product/create/', views.create_product, name='create_product'),
    path('product/update/<int:pk>/', views.update_product, name='update_product'),
    path('product/delete/<int:pk>/', views.delete_product, name='delete_product'),
]
