# Tienda de Cómics - Prueba Sumativa 3 (TI3041)

Aplicación Django con dos caras sobre la misma base de datos:

- **Panel de administración** (`/admin/`): el personal mantiene editoriales y cómics (con portada).
- **Sitio público** (`/`): cualquier persona ve el catálogo, busca, filtra por editorial y reserva un cómic sin crear cuenta.

## Integrante

- Miguel Cabrera Díaz

## Cómo ejecutarlo

```bash
python -m venv .venv
.venv\Scripts\activate          # En Windows
pip install -r requirements.txt
python manage.py runserver
```

Luego abrir http://127.0.0.1:8000/

La base de datos `db.sqlite3` ya viene con los usuarios, el grupo y los datos de prueba.

## Usuarios

| Usuario | Contraseña  | Grupo  | Staff | Superusuario |
|---------|-------------|--------|-------|--------------|
| admin   | Inacap.2026 | -      | Sí    | Sí           |
| tienda  | Inacap.2026 | Tienda | Sí    | No           |

## Rutas

| URL                       | Qué muestra                          |
|---------------------------|--------------------------------------|
| `/`                       | Catálogo con búsqueda y filtro       |
| `/comic/<id>/`            | Detalle del cómic y formulario       |
| `/reserva/<codigo>/`      | Comprobante de la reserva            |
| `/admin/`                 | Panel de administración              |
