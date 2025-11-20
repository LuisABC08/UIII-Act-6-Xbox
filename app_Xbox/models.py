from django.db import models

# ==========================================
# MODELO 1: PROVEEDOR (Tabla independiente)
# ==========================================
class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

# ==========================================
# MODELO 2: ALMACEN (Tabla independiente)
# ==========================================
class Almacen(models.Model):
    # En la imagen ID_Almacen es varchar, por lo que lo definimos manual
    id_almacen = models.CharField(max_length=50, primary_key=True, verbose_name="ID Almacen")
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} ({self.id_almacen})"

# ==========================================
# MODELO 3: CLIENTES (Tabla independiente)
# ==========================================
class Clientes(models.Model):
    # En la imagen ID_Cliente es varchar
    id_cliente = models.CharField(max_length=50, primary_key=True, verbose_name="ID Cliente")
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# ==========================================
# MODELO 4: VIDEOJUEGO (Relación con Proveedor)
# ==========================================
class Videojuego(models.Model):
    id_videojuego = models.AutoField(primary_key=True)
    # Relación: Un proveedor suministra el videojuego
    id_proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, verbose_name="Proveedor")
    titulo = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    plataforma = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_lanzamiento = models.DateField()
    desarrollador = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.titulo} ({self.plataforma})"

# ==========================================
# MODELO 5: INVENTARIO (Relación con Almacen y Videojuego)
# ==========================================
class Inventario(models.Model):
    # ID_Inventario es varchar en la imagen
    id_inventario = models.CharField(max_length=50, primary_key=True, verbose_name="ID Inventario")
    id_almacen = models.ForeignKey(Almacen, on_delete=models.CASCADE, verbose_name="Almacén")
    id_videojuego = models.ForeignKey(Videojuego, on_delete=models.CASCADE, verbose_name="Videojuego")
    cantidad_stock = models.IntegerField()
    precio_compra_unitario = models.IntegerField()
    precio_venta_unitario = models.IntegerField()

    def __str__(self):
        return f"Stock: {self.cantidad_stock} - {self.id_videojuego}"

# ==========================================
# MODELO 6: VENTA (Relación con Videojuego y Cliente)
# ==========================================
class Venta(models.Model):
    id_venta = models.AutoField(primary_key=True)
    id_videojuego = models.ForeignKey(Videojuego, on_delete=models.CASCADE)
    id_cliente = models.ForeignKey(Clientes, on_delete=models.CASCADE, verbose_name="Cliente")
    total_venta = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_venta = models.DateTimeField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=50)
    descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Venta {self.id_venta} - {self.id_cliente}"