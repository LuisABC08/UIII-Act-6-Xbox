from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_xbox, name='inicio'),
    path('proveedor/agregar/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedor/ver/', views.ver_proveedores, name='ver_proveedores'),
    path('proveedor/actualizar/<int:id>/', views.actualizar_proveedor, name='actualizar_proveedor'),
    path('proveedor/realizar_actualizacion/<int:id>/', views.realizar_actualizacion_proveedor, name='realizar_actualizacion_proveedor'),
    path('proveedor/borrar/<int:id>/', views.borrar_proveedor, name='borrar_proveedor'),

# ... rutas anteriores ...
    
    # Rutas para Videojuego
    path('videojuego/agregar/', views.agregar_videojuego, name='agregar_videojuego'),
    path('videojuego/ver/', views.ver_videojuegos, name='ver_videojuegos'),
    path('videojuego/actualizar/<int:id>/', views.actualizar_videojuego, name='actualizar_videojuego'),
    path('videojuego/realizar_actualizacion/<int:id>/', views.realizar_actualizacion_videojuego, name='realizar_actualizacion_videojuego'),
    path('videojuego/borrar/<int:id>/', views.borrar_videojuego, name='borrar_videojuego'),

    path('cliente/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('cliente/ver/', views.ver_clientes, name='ver_clientes'),
    # Nota el uso de str:id porque id_cliente es texto/varchar
    path('cliente/actualizar/<str:id>/', views.actualizar_cliente, name='actualizar_cliente'), 
    path('cliente/realizar_actualizacion/<str:id>/', views.realizar_actualizacion_cliente, name='realizar_actualizacion_cliente'),
    path('cliente/borrar/<str:id>/', views.borrar_cliente, name='borrar_cliente'),

    path('venta/agregar/', views.agregar_venta, name='agregar_venta'),
    path('venta/ver/', views.ver_ventas, name='ver_ventas'),
    path('venta/actualizar/<int:id>/', views.actualizar_venta, name='actualizar_venta'),
    path('venta/realizar_actualizacion/<int:id>/', views.realizar_actualizacion_venta, name='realizar_actualizacion_venta'),
    path('venta/borrar/<int:id>/', views.borrar_venta, name='borrar_venta'),

    path('almacen/agregar/', views.agregar_almacen, name='agregar_almacen'),
    path('almacen/ver/', views.ver_almacenes, name='ver_almacenes'),
    path('almacen/actualizar/<str:id>/', views.actualizar_almacen, name='actualizar_almacen'),
    path('almacen/realizar_actualizacion/<str:id>/', views.realizar_actualizacion_almacen, name='realizar_actualizacion_almacen'),
    path('almacen/borrar/<str:id>/', views.borrar_almacen, name='borrar_almacen'),

    path('inventario/agregar/', views.agregar_inventario, name='agregar_inventario'),
    path('inventario/ver/', views.ver_inventario, name='ver_inventario'),
    path('inventario/actualizar/<str:id>/', views.actualizar_inventario, name='actualizar_inventario'),
    path('inventario/realizar_actualizacion/<str:id>/', views.realizar_actualizacion_inventario, name='realizar_actualizacion_inventario'),
    path('inventario/borrar/<str:id>/', views.borrar_inventario, name='borrar_inventario'),



]