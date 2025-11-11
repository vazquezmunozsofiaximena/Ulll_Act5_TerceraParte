from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria , Producto , Proveedor

def inicio_boutique(request):
    total_categorias = Categoria.objects.count()
    total_productos = Producto.objects.count()
    total_proveedores = Proveedor.objects.count()

    categorias = Categoria.objects.all().order_by('-fechacreacion')[:5]
    productos = Producto.objects.all().order_by('-fechaagregado')[:4]
    proveedores = Proveedor.objects.all().order_by('nombre')[:4]

    return render(request, 'inicio.html', {
        'total_categorias': total_categorias,
        'total_productos': total_productos,
        'total_proveedores': total_proveedores,
        'categorias': categorias,
        'productos': productos,
        'proveedores': proveedores,
    })

# Agregar categoría
def agregar_categoria(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        tipo = request.POST.get('tipo')
        slug = request.POST.get('slug')
        activo = True if request.POST.get('activo') == 'on' else False

        Categoria.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            tipo=tipo,
            slug=slug,
            activo=activo
        )
        return redirect('ver_categorias')
    return render(request, 'categoria/agregar_categoria.html')

# Ver todas
def ver_categorias(request):
    categorias = Categoria.objects.all().order_by('nombre')
    return render(request, 'categoria/ver_categorias.html', {'categorias': categorias})

# Actualizar
def actualizar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    return render(request, 'categoria/actualizar_categoria.html', {'categoria': categoria})

def realizar_actualizacion_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.nombre = request.POST.get('nombre')
        categoria.descripcion = request.POST.get('descripcion')
        categoria.tipo = request.POST.get('tipo')
        categoria.slug = request.POST.get('slug')
        categoria.activo = True if request.POST.get('activo') == 'on' else False
        categoria.save()
        return redirect('ver_categorias')
    return redirect('ver_categorias')

# Borrar
def borrar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('ver_categorias')
    return render(request, 'categoria/borrar_categoria.html', {'categoria': categoria})


# AGREGAR PRODUCTO
def agregar_producto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        precio = request.POST.get('precio')
        stock = request.POST.get('stock')
        categoria_id = request.POST.get('idcategoria2')  # toma el valor del select

        if categoria_id:  # 🔹 Asegurarse de que no venga vacío
            categoria = get_object_or_404(Categoria, id=categoria_id)
            Producto.objects.create(
                nombre=nombre,
                descripcion=descripcion,
                precio=precio,
                stock=stock,
                idcategoria2=categoria
            )
            return redirect('ver_productos')
        else:
            return render(request, 'producto/agregar_producto.html', {
                'categorias': Categoria.objects.all(),
                'error': 'Por favor selecciona una categoría.'
            })

    categorias = Categoria.objects.all()
    return render(request, 'producto/agregar_producto.html', {'categorias': categorias})

# VER PRODUCTOS
def ver_productos(request):
    productos = Producto.objects.all().order_by('nombre')
    return render(request, 'producto/ver_productos.html', {'productos': productos})

# ACTUALIZAR PRODUCTO
def actualizar_producto(request, idproducto):
    producto = get_object_or_404(Producto, id=idproducto)
    categorias = Categoria.objects.all()

    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.descripcion = request.POST.get('descripcion')
        producto.precio = request.POST.get('precio')
        producto.stock = request.POST.get('stock')

        # ✅ Obtener la categoría seleccionada
        idcategoria2 = request.POST.get('idcategoria2')
        if idcategoria2:
            producto.idcategoria2_id = int(idcategoria2)

        producto.save()
        return redirect('ver_productos')

    return render(request, 'producto/actualizar_producto.html', {
        'producto': producto,
        'categorias': categorias
    })

# BORRAR PRODUCTO
def borrar_producto(request, idproducto):
    producto = get_object_or_404(Producto, id=idproducto)
    if request.method == 'POST':
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'producto/borrar_producto.html', {'producto': producto})


def agregar_proveedor(request):
    productos = Producto.objects.all()
    if request.method == 'POST':
        producto_id = request.POST.get('id_producto2')
        producto = get_object_or_404(Producto, id=producto_id)
        Proveedor.objects.create(
            nombre=request.POST.get('nombre'),
            email=request.POST.get('email'),
            telefono=request.POST.get('telefono'),
            direccion=request.POST.get('direccion'),
            ciudad=request.POST.get('ciudad'),
            pais=request.POST.get('pais'),
            id_producto2=producto
        )
        return redirect('ver_proveedores')
    return render(request, 'proveedor/agregar_proveedor.html', {'productos': productos})


def ver_proveedores(request):
    proveedores = Proveedor.objects.select_related('id_producto2').all()
    return render(request, 'proveedor/ver_proveedores.html', {'proveedores': proveedores})


def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    productos = Producto.objects.all()
    if request.method == 'POST':
        proveedor.nombre = request.POST.get('nombre')
        proveedor.email = request.POST.get('email')
        proveedor.telefono = request.POST.get('telefono')
        proveedor.direccion = request.POST.get('direccion')
        proveedor.ciudad = request.POST.get('ciudad')
        proveedor.pais = request.POST.get('pais')
        proveedor.id_producto2_id = request.POST.get('id_producto2')
        proveedor.save()
        return redirect('ver_proveedores')
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor, 'productos': productos})


def borrar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('ver_proveedores')
    return render(request, 'proveedor/borrar_proveedor.html', {'proveedor': proveedor})
