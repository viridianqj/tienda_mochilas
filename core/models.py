from django.db import models

# Create your models here.

class Mochila(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.IntegerField()

    def __str__(self):
        return self.nombre
    
# =========================
#   ENTIDADES PRINCIPALES
# =========================

class Cliente(models.Model):
    id_cliente = models.AutoField(primary_key=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    fecha_registro = models.DateField(auto_now_add=True)
    tipo_documento = models.CharField(max_length=50)  # cédula, pasaporte, etc.
    numero_documento = models.CharField(max_length=50, unique=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    estado = models.BooleanField(default=True)  # activo/inactivo

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class Direccion(models.Model):
    id_direccion = models.AutoField(primary_key=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='direcciones')
    tipo_direccion = models.CharField(max_length=50)  # envío, facturación
    calle = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=20)
    pais = models.CharField(max_length=50)
    direccion_predeterminada = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.ciudad}, {self.pais}"


class Categoria(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Marca(models.Model):
    id_marca = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True)
    nombre_empresa = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre_empresa


class Producto(models.Model):
    id_producto = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos')
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='productos')
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True, related_name='productos')
    material = models.CharField(max_length=100)
    capacidad_litros = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    peso_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    color = models.CharField(max_length=50)
    dimensiones = models.CharField(max_length=100, help_text="alto x ancho x profundo")
    stock_disponible = models.IntegerField(default=0)
    imagen_url = models.URLField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)  # activo/descontinuado

    def __str__(self):
        return self.nombre


# =========================
#   PEDIDOS Y PAGOS
# =========================

class Pedido(models.Model):
    id_pedido = models.AutoField(primary_key=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    fecha_pedido = models.DateTimeField(auto_now_add=True)
    fecha_entrega_estimada = models.DateField(null=True, blank=True)
    fecha_entrega_real = models.DateField(null=True, blank=True)
    estado_pedido = models.CharField(
        max_length=50,
        choices=[
            ('pendiente', 'Pendiente'),
            ('procesando', 'Procesando'),
            ('enviado', 'Enviado'),
            ('entregado', 'Entregado'),
            ('cancelado', 'Cancelado'),
        ],
        default='pendiente'
    )
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    impuesto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    costo_envio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    direccion_envio = models.ForeignKey(Direccion, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Pedido #{self.id_pedido} - {self.cliente}"


class DetallePedido(models.Model):
    id_detalle = models.AutoField(primary_key=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='detalles')
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"


class Pago(models.Model):
    id_pago = models.AutoField(primary_key=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='pagos')
    fecha_pago = models.DateTimeField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=50)  # tarjeta, efectivo, PSE...
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    estado_pago = models.CharField(
        max_length=20,
        choices=[
            ('pendiente', 'Pendiente'),
            ('aprobado', 'Aprobado'),
            ('rechazado', 'Rechazado'),
        ],
        default='pendiente'
    )
    referencia_transaccion = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"Pago #{self.id_pago} - {self.estado_pago}"


# =========================
#   INVENTARIO Y RESEÑAS
# =========================

class Inventario(models.Model):
    id_inventario = models.AutoField(primary_key=True)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='movimientos')
    tipo_movimiento = models.CharField(max_length=20)  # entrada, salida, ajuste
    cantidad = models.IntegerField()
    fecha_movimiento = models.DateTimeField(auto_now_add=True)
    motivo = models.TextField(blank=True)
    usuario_responsable = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.tipo_movimiento} - {self.producto.nombre}"


class Reseña(models.Model):
    id_reseña = models.AutoField(primary_key=True)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='reseñas')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='reseñas')
    calificacion = models.PositiveIntegerField()  # 1 a 5
    comentario = models.TextField()
    fecha_reseña = models.DateTimeField(auto_now_add=True)
    verificado = models.BooleanField(default=False)  # compró el producto

    def __str__(self):
        return f"Reseña de {self.cliente} ({self.calificacion}/5)"
