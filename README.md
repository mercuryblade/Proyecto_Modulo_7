# Alke Wallet - Sistema de Billetera Virtual

Proyecto Django para gestión de billetera virtual con operaciones CRUD completas.

## Estructura del Proyecto

```
backend/
├── alke_wallet/           # Configuración del proyecto Django
│   ├── __init__.py
│   ├── settings.py        # Configuración (SQLite)
│   ├── urls.py            # URLs principales
│   ├── wsgi.py
│   └── asgi.py
├── wallet/                # Aplicación principal
│   ├── __init__.py
│   ├── admin.py           # Configuración del admin
│   ├── apps.py
│   ├── forms.py           # Formularios
│   ├── models.py          # Modelos (Usuario, Transaccion)
│   ├── urls.py            # URLs de la app
│   ├── views.py           # Vistas CRUD
│   └── migrations/        # Migraciones
├── templates/             # Templates HTML
│   ├── base.html
│   └── wallet/
│       ├── home.html
│       ├── usuario_*.html
│       └── transaccion_*.html
├── static/                # Archivos estáticos
├── manage.py
├── main.py               # Entry point
└── pyproject.toml        # Dependencias
```

## Modelos

### Usuario
- `nombre`: CharField (max 100)
- `email`: EmailField (único)
- `saldo`: DecimalField (12 dígitos, 2 decimales)
- `fecha_creacion`: DateTimeField (auto)
- `fecha_actualizacion`: DateTimeField (auto)

### Transaccion
- `monto`: DecimalField (12 dígitos, 2 decimales)
- `fecha`: DateTimeField (auto_now_add)
- `tipo`: CharField (choices: ingreso/egreso)
- `usuario`: ForeignKey a Usuario
- `descripcion`: CharField (opcional)

## URLs Disponibles

| URL | Vista | Descripción |
|-----|-------|-------------|
| `/` | home | Dashboard |
| `/usuarios/` | usuario_lista | Listar usuarios |
| `/usuarios/crear/` | usuario_crear | Crear usuario |
| `/usuarios/<id>/` | usuario_detalle | Ver usuario |
| `/usuarios/<id>/editar/` | usuario_editar | Editar usuario |
| `/usuarios/<id>/eliminar/` | usuario_eliminar | Eliminar usuario |
| `/transacciones/` | transaccion_lista | Listar transacciones |
| `/transacciones/crear/` | transaccion_crear | Crear transacción |
| `/transacciones/<id>/` | transaccion_detalle | Ver transacción |
| `/transacciones/<id>/editar/` | transaccion_editar | Editar transacción |
| `/transacciones/<id>/eliminar/` | transaccion_eliminar | Eliminar transacción |

## Instalación Local

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instalar dependencias
pip install django

# Aplicar migraciones
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## Características

- ✅ CRUD completo para Usuarios
- ✅ CRUD completo para Transacciones
- ✅ Actualización automática de saldos
- ✅ Validación de saldo para egresos
- ✅ Filtros en lista de transacciones
- ✅ Templates HTML responsivos
- ✅ Mensajes de confirmación/error
- ✅ Base de datos SQLite
