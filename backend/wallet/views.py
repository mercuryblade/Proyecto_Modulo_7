from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Count
from .models import Usuario, Transaccion
from .forms import UsuarioForm, TransaccionForm


# =============================================================================
# VISTAS PRINCIPALES
# =============================================================================

def home(request):
    """
    Vista principal - Dashboard con resumen.
    """
    total_usuarios = Usuario.objects.count()
    total_transacciones = Transaccion.objects.count()
    saldo_total = Usuario.objects.aggregate(total=Sum('saldo'))['total'] or 0
    
    ultimas_transacciones = Transaccion.objects.select_related('usuario')[:5]
    
    context = {
        'total_usuarios': total_usuarios,
        'total_transacciones': total_transacciones,
        'saldo_total': saldo_total,
        'ultimas_transacciones': ultimas_transacciones,
    }
    return render(request, 'wallet/home.html', context)


# =============================================================================
# CRUD USUARIOS
# =============================================================================

def usuario_lista(request):
    """
    Listar todos los usuarios.
    """
    usuarios = Usuario.objects.annotate(
        num_transacciones=Count('transacciones')
    ).order_by('-fecha_creacion')
    
    context = {
        'usuarios': usuarios,
    }
    return render(request, 'wallet/usuario_lista.html', context)


def usuario_detalle(request, pk):
    """
    Ver detalle de un usuario con sus transacciones.
    """
    usuario = get_object_or_404(Usuario, pk=pk)
    transacciones = usuario.transacciones.all()[:10]
    
    context = {
        'usuario': usuario,
        'transacciones': transacciones,
    }
    return render(request, 'wallet/usuario_detalle.html', context)


def usuario_crear(request):
    """
    Crear un nuevo usuario.
    """
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            messages.success(request, f'Usuario "{usuario.nombre}" creado exitosamente.')
            return redirect('usuario_lista')
    else:
        form = UsuarioForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Usuario',
        'boton': 'Crear',
    }
    return render(request, 'wallet/usuario_form.html', context)


def usuario_editar(request, pk):
    """
    Editar un usuario existente.
    """
    usuario = get_object_or_404(Usuario, pk=pk)
    
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, f'Usuario "{usuario.nombre}" actualizado exitosamente.')
            return redirect('usuario_lista')
    else:
        form = UsuarioForm(instance=usuario)
    
    context = {
        'form': form,
        'titulo': f'Editar Usuario: {usuario.nombre}',
        'boton': 'Guardar Cambios',
        'usuario': usuario,
    }
    return render(request, 'wallet/usuario_form.html', context)


def usuario_eliminar(request, pk):
    """
    Eliminar un usuario.
    """
    usuario = get_object_or_404(Usuario, pk=pk)
    
    if request.method == 'POST':
        nombre = usuario.nombre
        usuario.delete()
        messages.success(request, f'Usuario "{nombre}" eliminado exitosamente.')
        return redirect('usuario_lista')
    
    context = {
        'usuario': usuario,
    }
    return render(request, 'wallet/usuario_confirmar_eliminar.html', context)


# =============================================================================
# CRUD TRANSACCIONES
# =============================================================================

def transaccion_lista(request):
    """
    Listar todas las transacciones.
    """
    transacciones = Transaccion.objects.select_related('usuario').order_by('-fecha')
    
    # Filtros opcionales
    tipo = request.GET.get('tipo')
    usuario_id = request.GET.get('usuario')
    
    if tipo:
        transacciones = transacciones.filter(tipo=tipo)
    if usuario_id:
        transacciones = transacciones.filter(usuario_id=usuario_id)
    
    usuarios = Usuario.objects.all()
    
    context = {
        'transacciones': transacciones,
        'usuarios': usuarios,
        'filtro_tipo': tipo,
        'filtro_usuario': usuario_id,
    }
    return render(request, 'wallet/transaccion_lista.html', context)


def transaccion_detalle(request, pk):
    """
    Ver detalle de una transacción.
    """
    transaccion = get_object_or_404(Transaccion, pk=pk)
    
    context = {
        'transaccion': transaccion,
    }
    return render(request, 'wallet/transaccion_detalle.html', context)


def transaccion_crear(request):
    """
    Crear una nueva transacción.
    """
    if request.method == 'POST':
        form = TransaccionForm(request.POST)
        if form.is_valid():
            transaccion = form.save()
            messages.success(
                request, 
                f'Transacción de ${transaccion.monto} ({transaccion.tipo}) registrada exitosamente.'
            )
            return redirect('transaccion_lista')
    else:
        form = TransaccionForm()
    
    context = {
        'form': form,
        'titulo': 'Registrar Transacción',
        'boton': 'Registrar',
    }
    return render(request, 'wallet/transaccion_form.html', context)


def transaccion_editar(request, pk):
    """
    Editar una transacción existente.
    Nota: Solo permite editar descripción para mantener integridad del saldo.
    """
    transaccion = get_object_or_404(Transaccion, pk=pk)
    
    if request.method == 'POST':
        descripcion = request.POST.get('descripcion', '')
        transaccion.descripcion = descripcion
        transaccion.save(update_fields=['descripcion'])
        messages.success(request, 'Transacción actualizada exitosamente.')
        return redirect('transaccion_lista')
    
    context = {
        'transaccion': transaccion,
    }
    return render(request, 'wallet/transaccion_editar.html', context)


def transaccion_eliminar(request, pk):
    """
    Eliminar una transacción.
    """
    transaccion = get_object_or_404(Transaccion, pk=pk)
    
    if request.method == 'POST':
        transaccion.delete()
        messages.success(request, 'Transacción eliminada exitosamente.')
        return redirect('transaccion_lista')
    
    context = {
        'transaccion': transaccion,
    }
    return render(request, 'wallet/transaccion_confirmar_eliminar.html', context)
