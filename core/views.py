from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def inicio(request):
    """
    Página principal pública: muestra el catálogo general al público.
    """
    productos_destacados = [
        {'nombre': 'Laptop Dell Inspiron 15', 'categoria': 'Computadoras', 'precio': '$650.00', 'disponible': True},
        {'nombre': 'Monitor LG UltraGear 24"', 'categoria': 'Monitores', 'precio': '$185.00', 'disponible': True},
        {'nombre': 'Teclado Mecánico Redragon', 'categoria': 'Periféricos', 'precio': '$55.00', 'disponible': False},
    ]
    return render(request, 'core/inicio.html', {'productos': productos_destacados})

def registro(request):
    if request.user.is_authenticated:
        return redirect('panel')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('panel')
    else:
        form = UserCreationForm()

    return render(request, 'core/registro.html', {'form': form})

@login_required
def panel_control(request):
    """
    Tarjeta 1 (Privada): Control de Inventario y Bodega.
    """
    inventario = [
        {'codigo': 'PRD-001', 'producto': 'Laptop Dell Inspiron 15', 'stock': 12, 'costo': '$510.00', 'estado': 'Óptimo'},
        {'codigo': 'PRD-002', 'producto': 'Monitor LG UltraGear 24"', 'stock': 4, 'costo': '$140.00', 'estado': 'Stock Bajo'},
        {'codigo': 'PRD-003', 'producto': 'Teclado Mecánico Redragon', 'stock': 0, 'costo': '$38.00', 'estado': 'Agotado'},
        {'codigo': 'PRD-004', 'producto': 'Mouse Logitech G203', 'stock': 25, 'costo': '$22.00', 'estado': 'Óptimo'},
    ]
    return render(request, 'core/inventario.html', {'inventario': inventario})

@login_required
def reportes(request):
    """
    Tarjeta 2 (Privada): Reportes Financieros y Ventas.
    """
    ventas_recientes = [
        {'factura': '#FAC-104', 'cliente': 'Carlos Méndez', 'total': '$650.00', 'fecha': 'Hoy, 10:15 AM'},
        {'factura': '#FAC-103', 'cliente': 'Ana Martínez', 'total': '$240.00', 'fecha': 'Ayer, 4:30 PM'},
        {'factura': '#FAC-102', 'cliente': 'Sofía Gómez', 'total': '$185.00', 'fecha': '25 Nov 2026'},
    ]
    return render(request, 'core/reportes.html', {
        'ingresos_mes': '$4,820.00',
        'ventas_totales': 34,
        'producto_estrella': 'Laptop Dell Inspiron 15',
        'ventas': ventas_recientes
    })