from django.contrib import admin
from .models import Cliente, Mujer, Hombre, Ninas, Ninos, Pedido, Reseña

admin.site.register(Cliente)
admin.site.register(Mujer)
admin.site.register(Hombre)
admin.site.register(Ninas)
admin.site.register(Ninos)
admin.site.register(Pedido)
admin.site.register(Reseña)

admin.site.site_header = "Panel de Administración - Tienda de Ropa"
admin.site.site_title = "Tienda de Ropa"
admin.site.index_title = "Bienvenido/a al panel de control"
