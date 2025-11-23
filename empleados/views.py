from django.shortcuts import render, redirect
from .models import Empleado, Cargo

def lista_empleados(request):
    cargos = Cargo.objects.all()
    
    cargo_id = request.GET.get('cargo', '')
    
    if cargo_id:
        empleados = Empleado.objects.filter(cargo_id=cargo_id, activo=True)
        cargo_actual = Cargo.objects.get(id=cargo_id)
    else:
        empleados = Empleado.objects.filter(activo=True)
        cargo_actual = None
    
    return render(request, 'empleados/lista_empleados.html', {
        'empleados': empleados,
        'cargos': cargos,
        'cargo_actual': cargo_actual
    })

def detalle_empleado(request, empleado_id):
    empleado = Empleado.objects.get(id=empleado_id)
    return render(request, 'empleados/detalle_empleado.html', {
        'empleado': empleado
    })

def agregar_cargo(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion', '')
        salario = request.POST.get('salario', 0)
        
        Cargo.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            salario_base=salario
        )
        return redirect('/')
    
    return render(request, 'empleados/agregar_cargo.html')

def agregar_empleado(request):
    cargos = Cargo.objects.all()
    
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        cedula = request.POST.get('cedula')
        email = request.POST.get('email', '')
        telefono = request.POST.get('telefono', '')
        fecha = request.POST.get('fecha')
        cargo_id = request.POST.get('cargo')
        
        cargo = Cargo.objects.get(id=cargo_id)
        
        Empleado.objects.create(
            nombre=nombre,
            apellido=apellido,
            cedula=cedula,
            email=email,
            telefono=telefono,
            fecha_contratacion=fecha,
            cargo=cargo,
            activo=True
        )
        return redirect('/')
    
    return render(request, 'empleados/agregar_empleado.html', {
        'cargos': cargos
    })

