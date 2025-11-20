from django.shortcuts import render, redirect, get_object_or_404
from .models import Proveedor, Videojuego, Clientes, Venta, Almacen, Inventario
from decimal import Decimal

# Vista de Inicio
def inicio_xbox(request):
    return render(request, "inicio.html")

# --- CRUD PROVEEDOR ---

def agregar_proveedor(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        contacto = request.POST.get("contacto")
        telefono = request.POST.get("telefono")
        email = request.POST.get("email")
        direccion = request.POST.get("direccion")
        # Guardar sin validar
        Proveedor.objects.create(
            nombre=nombre, contacto=contacto, telefono=telefono, 
            email=email, direccion=direccion
        )
        return redirect("ver_proveedores")
    return render(request, "proveedor/agregar_proveedor.html")

def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, "proveedor/ver_proveedores.html", {"proveedores": proveedores})

def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id_proveedor=id)
    return render(request, "proveedor/actualizar_proveedor.html", {"proveedor": proveedor})

def realizar_actualizacion_proveedor(request, id):
    if request.method == "POST":
        proveedor = get_object_or_404(Proveedor, id_proveedor=id)
        proveedor.nombre = request.POST.get("nombre")
        proveedor.contacto = request.POST.get("contacto")
        proveedor.telefono = request.POST.get("telefono")
        proveedor.email = request.POST.get("email")
        proveedor.direccion = request.POST.get("direccion")
        proveedor.save()
    return redirect("ver_proveedores")

def borrar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id_proveedor=id)
    proveedor.delete()
    return redirect("ver_proveedores")

 # Asegúrate de importar Videojuego

# ... (Código anterior de Proveedor) ...

# ==========================================
# CRUD: VIDEOJUEGO
# ==========================================

def agregar_videojuego(request):
    # Obtenemos los proveedores para llenar el <select> en el HTML
    proveedores = Proveedor.objects.all()
    
    if request.method == "POST":
        id_proveedor_input = request.POST.get("id_proveedor")
        
        # Obtenemos el objeto proveedor usando el ID del formulario
        proveedor_obj = get_object_or_404(Proveedor, id_proveedor=id_proveedor_input)
        
        titulo = request.POST.get("titulo")
        genero = request.POST.get("genero")
        plataforma = request.POST.get("plataforma")
        precio = request.POST.get("precio")
        fecha_lanzamiento = request.POST.get("fecha_lanzamiento")
        desarrollador = request.POST.get("desarrollador")
        
        Videojuego.objects.create(
            id_proveedor=proveedor_obj,
            titulo=titulo,
            genero=genero,
            plataforma=plataforma,
            precio=precio,
            fecha_lanzamiento=fecha_lanzamiento,
            desarrollador=desarrollador
        )
        return redirect("ver_videojuegos")
        
    return render(request, "videojuego/agregar_videojuego.html", {"proveedores": proveedores})

def ver_videojuegos(request):
    videojuegos = Videojuego.objects.all()
    return render(request, "videojuego/ver_videojuegos.html", {"videojuegos": videojuegos})

def actualizar_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, id_videojuego=id)
    proveedores = Proveedor.objects.all() # Necesario para cambiar el proveedor si se desea
    return render(request, "videojuego/actualizar_videojuego.html", {
        "videojuego": videojuego, 
        "proveedores": proveedores
    })

def realizar_actualizacion_videojuego(request, id):
    if request.method == "POST":
        videojuego = get_object_or_404(Videojuego, id_videojuego=id)
        
        # Actualizar FK
        id_proveedor_input = request.POST.get("id_proveedor")
        proveedor_obj = get_object_or_404(Proveedor, id_proveedor=id_proveedor_input)
        
        videojuego.id_proveedor = proveedor_obj
        videojuego.titulo = request.POST.get("titulo")
        videojuego.genero = request.POST.get("genero")
        videojuego.plataforma = request.POST.get("plataforma")
        videojuego.precio = request.POST.get("precio")
        videojuego.fecha_lanzamiento = request.POST.get("fecha_lanzamiento")
        videojuego.desarrollador = request.POST.get("desarrollador")
        
        videojuego.save()
    return redirect("ver_videojuegos")

def borrar_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, id_videojuego=id)
    videojuego.delete()
    return redirect("ver_videojuegos")


# ==========================================
# CRUD: CLIENTES
# ==========================================

def agregar_cliente(request):
    if request.method == "POST":
        # Como el ID no es automático, debemos pedirlo
        id_cliente = request.POST.get("id_cliente")
        nombre = request.POST.get("nombre")
        apellido = request.POST.get("apellido")
        email = request.POST.get("email")
        telefono = request.POST.get("telefono")
        
        # Guardamos el registro
        Clientes.objects.create(
            id_cliente=id_cliente,
            nombre=nombre,
            apellido=apellido,
            email=email,
            telefono=telefono
        )
        return redirect("ver_clientes")
    
    return render(request, "cliente/agregar_cliente.html")

def ver_clientes(request):
    clientes = Clientes.objects.all()
    return render(request, "cliente/ver_clientes.html", {"clientes": clientes})

def actualizar_cliente(request, id):
    # Buscamos por pk (primary key) ya que id_cliente es la llave
    cliente = get_object_or_404(Clientes, pk=id)
    return render(request, "cliente/actualizar_cliente.html", {"cliente": cliente})

def realizar_actualizacion_cliente(request, id):
    if request.method == "POST":
        cliente = get_object_or_404(Clientes, pk=id)
        
        # El ID no se suele editar porque es llave primaria, editamos lo demás
        cliente.nombre = request.POST.get("nombre")
        cliente.apellido = request.POST.get("apellido")
        cliente.email = request.POST.get("email")
        cliente.telefono = request.POST.get("telefono")
        
        cliente.save()
    return redirect("ver_clientes")

def borrar_cliente(request, id):
    cliente = get_object_or_404(Clientes, pk=id)
    cliente.delete()
    return redirect("ver_clientes")



# ==========================================
# CRUD: VENTA
# ==========================================

def agregar_venta(request):
    # Cargamos listas para los <select>
    videojuegos = Videojuego.objects.all()
    clientes = Clientes.objects.all()

    if request.method == "POST":
        id_videojuego_input = request.POST.get("id_videojuego")
        id_cliente_input = request.POST.get("id_cliente")
        metodo_pago = request.POST.get("metodo_pago")
        descuento_val = request.POST.get("descuento")
        observaciones = request.POST.get("observaciones")

        # Obtener objetos
        juego_obj = get_object_or_404(Videojuego, id_videojuego=id_videojuego_input)
        cliente_obj = get_object_or_404(Clientes, id_cliente=id_cliente_input)

        # Lógica simple de cálculo: Precio Juego - Descuento
        try:
            descuento_decimal = Decimal(descuento_val) if descuento_val else Decimal(0)
            total_calculado = juego_obj.precio - descuento_decimal
        except:
            total_calculado = 0 # Por si fallan los datos

        Venta.objects.create(
            id_videojuego=juego_obj,
            id_cliente=cliente_obj,
            metodo_pago=metodo_pago,
            descuento=descuento_decimal,
            total_venta=total_calculado,
            observaciones=observaciones
        )
        return redirect("ver_ventas")

    return render(request, "venta/agregar_venta.html", {
        "videojuegos": videojuegos,
        "clientes": clientes
    })

def ver_ventas(request):
    ventas = Venta.objects.all()
    return render(request, "venta/ver_ventas.html", {"ventas": ventas})

def actualizar_venta(request, id):
    venta = get_object_or_404(Venta, id_venta=id)
    videojuegos = Videojuego.objects.all()
    clientes = Clientes.objects.all()
    
    return render(request, "venta/actualizar_venta.html", {
        "venta": venta,
        "videojuegos": videojuegos,
        "clientes": clientes
    })

def realizar_actualizacion_venta(request, id):
    if request.method == "POST":
        venta = get_object_or_404(Venta, id_venta=id)
        
        # Actualizar FKs
        id_videojuego_input = request.POST.get("id_videojuego")
        id_cliente_input = request.POST.get("id_cliente")
        
        juego_obj = get_object_or_404(Videojuego, id_videojuego=id_videojuego_input)
        cliente_obj = get_object_or_404(Clientes, id_cliente=id_cliente_input)
        
        venta.id_videojuego = juego_obj
        venta.id_cliente = cliente_obj
        venta.metodo_pago = request.POST.get("metodo_pago")
        
        # Recalcular total si cambia el descuento o el juego
        descuento_val = request.POST.get("descuento")
        descuento_decimal = Decimal(descuento_val) if descuento_val else Decimal(0)
        
        venta.descuento = descuento_decimal
        venta.total_venta = juego_obj.precio - descuento_decimal # Recálculo automático
        venta.observaciones = request.POST.get("observaciones")
        
        venta.save()
    return redirect("ver_ventas")

def borrar_venta(request, id):
    venta = get_object_or_404(Venta, id_venta=id)
    venta.delete()
    return redirect("ver_ventas")



# ==========================================
# CRUD: ALMACÉN
# ==========================================

def agregar_almacen(request):
    if request.method == "POST":
        # ID manual
        id_almacen = request.POST.get("id_almacen")
        nombre = request.POST.get("nombre")
        direccion = request.POST.get("direccion")
        telefono = request.POST.get("telefono")

        Almacen.objects.create(
            id_almacen=id_almacen,
            nombre=nombre,
            direccion=direccion,
            telefono=telefono
        )
        return redirect("ver_almacenes")

    return render(request, "almacen/agregar_almacen.html")

def ver_almacenes(request):
    almacenes = Almacen.objects.all()
    return render(request, "almacen/ver_almacenes.html", {"almacenes": almacenes})

def actualizar_almacen(request, id):
    # Usamos pk porque el ID es manual (string)
    almacen = get_object_or_404(Almacen, pk=id)
    return render(request, "almacen/actualizar_almacen.html", {"almacen": almacen})

def realizar_actualizacion_almacen(request, id):
    if request.method == "POST":
        almacen = get_object_or_404(Almacen, pk=id)
        
        almacen.nombre = request.POST.get("nombre")
        almacen.direccion = request.POST.get("direccion")
        almacen.telefono = request.POST.get("telefono")
        
        almacen.save()
    return redirect("ver_almacenes")

def borrar_almacen(request, id):
    almacen = get_object_or_404(Almacen, pk=id)
    almacen.delete()
    return redirect("ver_almacenes")



# ==========================================
# CRUD: INVENTARIO
# ==========================================

def agregar_inventario(request):
    # Necesitamos Almacenes y Videojuegos para los selectores
    almacenes = Almacen.objects.all()
    videojuegos = Videojuego.objects.all()

    if request.method == "POST":
        id_inventario = request.POST.get("id_inventario") # Es Varchar (Manual)
        id_almacen_input = request.POST.get("id_almacen")
        id_videojuego_input = request.POST.get("id_videojuego")
        cantidad_stock = request.POST.get("cantidad_stock")
        precio_compra = request.POST.get("precio_compra_unitario")
        precio_venta = request.POST.get("precio_venta_unitario")

        # Obtener instancias de las llaves foráneas
        almacen_obj = get_object_or_404(Almacen, pk=id_almacen_input)
        videojuego_obj = get_object_or_404(Videojuego, pk=id_videojuego_input)

        Inventario.objects.create(
            id_inventario=id_inventario,
            id_almacen=almacen_obj,
            id_videojuego=videojuego_obj,
            cantidad_stock=cantidad_stock,
            precio_compra_unitario=precio_compra,
            precio_venta_unitario=precio_venta
        )
        return redirect("ver_inventario")

    return render(request, "inventario/agregar_inventario.html", {
        "almacenes": almacenes,
        "videojuegos": videojuegos
    })

def ver_inventario(request):
    inventario = Inventario.objects.all()
    return render(request, "inventario/ver_inventario.html", {"inventario": inventario})

def actualizar_inventario(request, id):
    # El ID es String (Varchar), así que django lo maneja como tal
    item = get_object_or_404(Inventario, pk=id)
    almacenes = Almacen.objects.all()
    videojuegos = Videojuego.objects.all()

    return render(request, "inventario/actualizar_inventario.html", {
        "item": item,
        "almacenes": almacenes,
        "videojuegos": videojuegos
    })

def realizar_actualizacion_inventario(request, id):
    if request.method == "POST":
        item = get_object_or_404(Inventario, pk=id)
        
        # Actualizar relaciones
        id_almacen_input = request.POST.get("id_almacen")
        id_videojuego_input = request.POST.get("id_videojuego")
        
        item.id_almacen = get_object_or_404(Almacen, pk=id_almacen_input)
        item.id_videojuego = get_object_or_404(Videojuego, pk=id_videojuego_input)
        
        # Actualizar datos numéricos
        item.cantidad_stock = request.POST.get("cantidad_stock")
        item.precio_compra_unitario = request.POST.get("precio_compra_unitario")
        item.precio_venta_unitario = request.POST.get("precio_venta_unitario")
        
        item.save()
    return redirect("ver_inventario")

def borrar_inventario(request, id):
    item = get_object_or_404(Inventario, pk=id)
    item.delete()
    return redirect("ver_inventario")