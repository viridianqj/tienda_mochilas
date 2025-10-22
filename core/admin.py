from django.contrib import admin
from .models import *

admin.site.register(Cliente)
admin.site.register(Direccion)
admin.site.register(Categoria)
admin.site.register(Marca)
admin.site.register(Proveedor)
admin.site.register(Producto)
admin.site.register(Pedido)
admin.site.register(DetallePedido)
admin.site.register(Pago)
admin.site.register(Inventario)
admin.site.register(Reseña)
admin.site.register(Mochila)