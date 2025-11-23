from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_empleados),
    path('empleado/<int:empleado_id>/', views.detalle_empleado),
    path('agregar-cargo/', views.agregar_cargo),
    path('agregar-empleado/', views.agregar_empleado),
]

