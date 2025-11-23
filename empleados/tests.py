from django.test import TestCase
from .models import Cargo, Empleado
from datetime import date

class CargoTest(TestCase):
    def test_crear_cargo(self):
        cargo = Cargo.objects.create(nombre='Cajero', salario_base=1200)
        self.assertEqual(cargo.nombre, 'Cajero')

class EmpleadoTest(TestCase):
    def setUp(self):
        self.cargo = Cargo.objects.create(nombre='Cajero', salario_base=1200)
    
    def test_crear_empleado(self):
        empleado = Empleado.objects.create(
            nombre='Juan',
            apellido='Pérez',
            cedula='1234567890',
            fecha_contratacion=date.today(),
            cargo=self.cargo
        )
        self.assertEqual(empleado.nombre, 'Juan')
        self.assertEqual(empleado.cargo.nombre, 'Cajero')
