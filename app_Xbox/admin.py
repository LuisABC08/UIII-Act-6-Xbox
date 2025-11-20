from django.contrib import admin
from .models import Proveedor, Almacen, Clientes, Videojuego, Inventario, Venta

admin.site.register(Proveedor)
admin.site.register(Almacen)
admin.site.register(Clientes)
admin.site.register(Videojuego)
admin.site.register(Inventario)
admin.site.register(Venta)