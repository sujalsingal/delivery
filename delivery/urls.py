from . import views
from django.urls import path

app_name = 'delivery'   # ✅ VERY IMPORTANT

urlpatterns = [
    path('', views.index, name='index'),
    path('delivery/<int:delivery_id>/', views.delivery_detail, name='delivery_detail'),
    path('add/', views.add_delivery, name='add_delivery'),
    path('update/<int:delivery_id>/', views.update_delivery_status, name='update_delivery_status'),
    path('delete/<int:delivery_id>/', views.delete_delivery, name='delete_delivery'),
]
