from django.db import models

# ===============================
# MODELO: CLIENTE
# ===============================
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)
    contraseña = models.CharField(max_length=100)
    calle = models.CharField(max_length=100)
    numero_casa = models.CharField(max_length=10)
    colonia = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=10)
    descripcion_direccion = models.TextField(blank=True, null=True)
    fecha_registro = models.DateField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=50, default="Tarjeta")

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ===============================
# PRODUCTOS POR CATEGORÍA
# ===============================
class ProductoBase(models.Model):
    nombre_producto = models.CharField(max_length=100)
    descripcion = models.TextField()
    talla = models.CharField(max_length=10)
    color = models.CharField(max_length=30)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    material = models.CharField(max_length=50)
    imagen = models.ImageField(upload_to='productos/')
    temporada = models.CharField(max_length=20)
    tipo = models.CharField(max_length=50)

    class Meta:
        abstract = True


class Mujer(ProductoBase): pass
class Hombre(ProductoBase): pass

class Ninas(ProductoBase):
    edad_recomendada = models.CharField(max_length=20)

class Ninos(ProductoBase):
    edad_recomendada = models.CharField(max_length=20)


# ===============================
# MODELO: FAVORITO
# ===============================
class Favorito(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nombre_producto = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='favoritos/')
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.nombre_producto} - {self.cliente.nombre}"


# ===============================
# MODELO: PEDIDO
# ===============================
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nombre_producto = models.CharField(max_length=100)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pedido = models.DateField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=50)
    estado = models.CharField(max_length=50, default="Pendiente")
    direccion = models.CharField(max_length=200)

    def __str__(self):
        return f"Pedido {self.id} - {self.cliente.nombre}"


# ===============================
# MODELO: RESEÑA
# ===============================
class Reseña(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    producto = models.CharField(max_length=100)
    calificacion = models.PositiveIntegerField()
    comentario = models.TextField()
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.cliente.nombre} - {self.producto}"
