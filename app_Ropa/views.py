from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Cliente, Mujer, Hombre, Ninas, Ninos, Pedido, Reseña

# ====================================
# VISTA PRINCIPAL (Inicio)
# ====================================
def inicio(request):
    return render(request, 'inicio.html')


# ====================================
# AUTENTICACIÓN DE CLIENTE
# ====================================
def inicio_sesion(request):
    if request.method == "POST":
        email = request.POST.get('email')
        contraseña = request.POST.get('contraseña')

        try:
            cliente = Cliente.objects.get(email=email, contraseña=contraseña)
            request.session['cliente_id'] = cliente.id
            messages.success(request, f"¡Bienvenido/a {cliente.nombre}!")
            return redirect('inicio')
        except Cliente.DoesNotExist:
            messages.error(request, "Correo o contraseña incorrectos.")
    return render(request, 'inicio_sesion.html')


def registro(request):
    if request.method == "POST":
        Cliente.objects.create(
            nombre=request.POST['nombre'],
            apellido=request.POST['apellido'],
            email=request.POST['email'],
            telefono=request.POST['telefono'],
            contraseña=request.POST['contraseña'],
            calle=request.POST['calle'],
            numero_casa=request.POST['numero_casa'],
            colonia=request.POST['colonia'],
            ciudad=request.POST['ciudad'],
            codigo_postal=request.POST['codigo_postal'],
            descripcion_direccion=request.POST['descripcion_direccion'],
            metodo_pago=request.POST['metodo_pago']
        )
        messages.success(request, "Registro exitoso. Ahora puedes iniciar sesión.")
        return redirect('inicio_sesion')
    return render(request, 'registro.html')


def cerrar_sesion(request):
    request.session.flush()
    messages.info(request, "Sesión cerrada correctamente.")
    return redirect('inicio')


# ====================================
# PERFIL DEL CLIENTE
# ====================================
def perfil_cliente(request):
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        return redirect('inicio_sesion')

    cliente = Cliente.objects.get(id=cliente_id)
    pedidos = Pedido.objects.filter(cliente=cliente)
    return render(request, 'perfil.html', {'cliente': cliente, 'pedidos': pedidos})


def editar_perfil(request):
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        return redirect('inicio_sesion')

    cliente = Cliente.objects.get(id=cliente_id)
    if request.method == "POST":
        for campo in ['nombre', 'apellido', 'telefono', 'calle', 'colonia', 'ciudad', 'codigo_postal', 'metodo_pago']:
            setattr(cliente, campo, request.POST.get(campo))
        cliente.save()
        messages.success(request, "Perfil actualizado correctamente.")
        return redirect('perfil')
    return render(request, 'editar_perfil.html', {'cliente': cliente})


# ====================================
# CATEGORÍAS DE PRODUCTOS
# ====================================
def mujer(request):
    productos = Mujer.objects.all()
    return render(request, 'mujer.html', {'productos': productos})


def hombre(request):
    productos = Hombre.objects.all()
    return render(request, 'hombre.html', {'productos': productos})


def ninas(request):
    productos = Ninas.objects.all()
    return render(request, 'ninas.html', {'productos': productos})


def ninos(request):
    productos = Ninos.objects.all()
    return render(request, 'ninos.html', {'productos': productos})


# ====================================
# CARRITO (Solo visible si inició sesión)
# ====================================
def carrito(request):
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        messages.warning(request, "Debes iniciar sesión para acceder al carrito.")
        return redirect('inicio_sesion')
    return render(request, 'carrito.html')


# ====================================
# FAVORITOS (💔 Sin modelo, por ahora)
# ====================================
# 🔧 Te faltaba el modelo Favorito, por eso daba error.
# Lo quitaré temporalmente para que el servidor funcione.

def favoritos(request):
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        return redirect('inicio_sesion')

    # En el futuro, cuando agregues el modelo Favorito, lo usarás así:
    # cliente = Cliente.objects.get(id=cliente_id)
    # favoritos = Favorito.objects.filter(cliente=cliente)
    # return render(request, 'favoritos.html', {'favoritos': favoritos})

    return render(request, 'favoritos.html')


# ====================================
# RESEÑAS
# ====================================
def reseñas(request):
    reseñas = Reseña.objects.all()

    if request.method == "POST":
        cliente_id = request.session.get('cliente_id')
        if not cliente_id:
            return redirect('inicio_sesion')

        cliente = Cliente.objects.get(id=cliente_id)
        Reseña.objects.create(
            cliente=cliente,
            producto=request.POST['producto'],
            calificacion=request.POST['calificacion'],
            comentario=request.POST['comentario']
        )
        messages.success(request, "Reseña enviada correctamente.")
        return redirect('reseñas')

    return render(request, 'reseñas.html', {'reseñas': reseñas})


def eliminar_reseña(request, id):
    reseña = Reseña.objects.get(id=id)
    reseña.delete()
    messages.success(request, "Reseña eliminada.")
    return redirect('reseñas')
