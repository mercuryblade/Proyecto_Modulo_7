"""
Entry point for the Django application.
This file initializes Django and applies migrations on startup.
"""
import os
import sys

# Add the backend directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alke_wallet.settings')

import django
django.setup()

# Apply migrations automatically on startup
from django.core.management import call_command
print("Applying migrations...")
call_command('migrate', '--run-syncdb', verbosity=1)
print("Migrations complete!")

# Import WSGI application
from alke_wallet.wsgi import application as app

# Create some sample data if the database is empty
from wallet.models import Usuario, Transaccion
from decimal import Decimal

if Usuario.objects.count() == 0:
    print("Creating sample data...")
    
    # Create sample users
    usuario1 = Usuario.objects.create(
        nombre="Juan Pérez",
        email="juan@example.com",
        saldo=Decimal("1000.00")
    )
    
    usuario2 = Usuario.objects.create(
        nombre="María García",
        email="maria@example.com",
        saldo=Decimal("500.00")
    )
    
    usuario3 = Usuario.objects.create(
        nombre="Carlos López",
        email="carlos@example.com",
        saldo=Decimal("750.00")
    )
    
    # Create sample transactions (without updating saldo since we set initial values)
    # Note: We'll create these directly without the save() override
    Transaccion.objects.bulk_create([
        Transaccion(usuario=usuario1, monto=Decimal("1000.00"), tipo="ingreso", descripcion="Saldo inicial"),
        Transaccion(usuario=usuario2, monto=Decimal("500.00"), tipo="ingreso", descripcion="Saldo inicial"),
        Transaccion(usuario=usuario3, monto=Decimal("750.00"), tipo="ingreso", descripcion="Saldo inicial"),
    ])
    
    print("Sample data created!")

if __name__ == "__main__":
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
