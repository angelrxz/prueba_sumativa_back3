# Tienda de Cómics — Taller final (TI3041)

Aplicación Django para una tienda de cómics. El personal administra editoriales y cómics desde el panel, y las personas con cuenta reservan desde el sitio o desde la API.

**Aplicación publicada:** https://miguelcabrera339.pythonanywhere.com

## Integrante

- Miguel Cabrera Díaz

## Qué incluye

- **Sitio** (`/`): catálogo con búsqueda y filtro, registro de cuentas, inicio y cierre de sesión, reservas con cuenta, comprobante y página *Mis reservas*.
- **Panel** (`/admin/`): editoriales, cómics con portada y reservas con la cuenta que las hizo.
- **API pública** (sin token): editoriales y cómics disponibles en formato JSON.
- **API privada** (con JWT): reservas propias, y cambios de precio, stock o disponibilidad para el staff.

## Cómo ejecutarlo en local

En Windows (PowerShell):

```powershell
git clone https://github.com/angelrxz/prueba_sumativa_back3.git
cd prueba_sumativa_back3
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Luego se abre el archivo `.env` y se reemplaza el valor de `DJANGO_SECRET_KEY` por una clave propia. Se puede generar con:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Finalmente:

```powershell
python manage.py runserver
```

Y se abre http://127.0.0.1:8000/. La base de datos `db.sqlite3` ya trae los usuarios, el grupo y los datos de prueba.

### Variables de entorno

El archivo `.env` no se sube al repositorio; `.env.example` muestra qué variables hay que definir.

| Variable | Para qué sirve | En local | En el servidor |
|---|---|---|---|
| `DJANGO_SECRET_KEY` | Clave secreta del proyecto | Una clave propia | Otra clave, que no está en el repositorio |
| `DJANGO_DEBUG` | Modo depuración | `True` | `False` |
| `DJANGO_ALLOWED_HOSTS` | Dominios a los que responde | `localhost,127.0.0.1` | `miguelcabrera339.pythonanywhere.com,localhost,127.0.0.1` |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Direcciones HTTPS que pueden enviar formularios | Vacía | `https://miguelcabrera339.pythonanywhere.com` |

## Usuarios de prueba

| Usuario | Contraseña | Grupo | Staff | Superusuario |
|---|---|---|---|---|
| admin | Inacap.2026 | — | Sí | Sí |
| tienda | Inacap.2026 | Tienda | Sí | No |
| cliente1 | Inacap.2026 | — | No | No |
| cliente2 | Inacap.2026 | — | No | No |

`cliente1` y `cliente2` ya tienen reservas de prueba.

## Rutas del sitio

| Ruta | Qué muestra | Sesión |
|---|---|---|
| `/` | Catálogo, con búsqueda (`?q=`) y filtro por editorial (`?editorial=`) | No |
| `/comic/<id>/` | Detalle del cómic y formulario de reserva | Solo para reservar |
| `/registro/` | Crear una cuenta | No |
| `/entrar/` | Iniciar sesión | No |
| `/salir/` | Cerrar sesión | Sí |
| `/mis-reservas/` | Reservas propias, de la más reciente a la más antigua | Sí |
| `/reserva/<codigo>/` | Comprobante de una reserva propia (una ajena responde 404) | Sí |
| `/admin/` | Panel de administración | Staff |

## API REST

Los ejemplos están escritos para una terminal Bash (Git Bash, Linux o macOS). Primero se define la dirección base:

```bash
URL=https://miguelcabrera339.pythonanywhere.com
```

Para las rutas con token, se pide uno en `/api/token/` y se guarda el valor de `access`:

```bash
TOKEN=pegue_aqui_el_token_de_acceso
```

| Método | Ruta | Token | Qué hace | Ejemplo |
|---|---|---|---|---|
| POST | `/api/token/` | No | Entrega el token de acceso (dura 30 minutos) y el de renovación (dura 1 día) | `curl -X POST $URL/api/token/ -H "Content-Type: application/json" -d '{"username":"cliente1","password":"Inacap.2026"}'` |
| POST | `/api/token/renovar/` | No | Entrega un token de acceso nuevo | `curl -X POST $URL/api/token/renovar/ -H "Content-Type: application/json" -d '{"refresh":"TOKEN_DE_RENOVACION"}'` |
| GET | `/api/editoriales/` | No | Lista las editoriales | `curl $URL/api/editoriales/` |
| GET | `/api/editoriales/<id>/` | No | Detalle de una editorial | `curl $URL/api/editoriales/1/` |
| GET | `/api/comics/` | No | Lista los cómics disponibles. Se puede filtrar por editorial y buscar por título, a la vez | `curl "$URL/api/comics/?editorial=1&buscar=sombra"` |
| GET | `/api/comics/<id>/` | No | Detalle de un cómic disponible | `curl $URL/api/comics/1/` |
| PATCH | `/api/comics/<id>/` | Sí, solo staff | Cambia el precio, el stock o la disponibilidad de un cómic | `curl -X PATCH $URL/api/comics/2/ -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"stock":10}'` |
| GET | `/api/reservas/` | Sí | Lista solo las reservas de la cuenta del token | `curl $URL/api/reservas/ -H "Authorization: Bearer $TOKEN"` |
| GET | `/api/reservas/<id>/` | Sí | Detalle de una reserva propia | `curl $URL/api/reservas/1/ -H "Authorization: Bearer $TOKEN"` |
| POST | `/api/reservas/` | Sí | Crea una reserva a nombre de la cuenta del token | `curl -X POST $URL/api/reservas/ -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"comic":1,"rut":"12.345.678-5","cantidad":2}'` |

Con un token de staff, `GET /api/comics/` también muestra los cómics no disponibles.

### Respuestas de error

| Código | Cuándo ocurre |
|---|---|
| 400 | Datos no válidos: RUT incorrecto, cantidad fuera de 1 a 3, cantidad mayor al stock, cómic agotado o no disponible, o un filtro de editorial que no es número |
| 401 | Ruta privada sin token, o con un token vencido o no válido |
| 403 | Una cuenta que no es staff intenta modificar un cómic |
| 404 | Registro inexistente, cómic no disponible o reserva de otra cuenta |
| 405 | Eliminar, reemplazar con PUT o cualquier otro método que la ruta no permite |

## Despliegue

La aplicación está publicada en PythonAnywhere, que conserva la base de datos SQLite y las portadas entre reinicios. En el servidor, el modo depuración está desactivado y la clave secreta se lee desde un archivo `.env` que solo existe allí. PythonAnywhere entrega directamente los archivos de `staticfiles/` (reunidos con `collectstatic`) y de `media/`, y obliga a usar HTTPS.

Para actualizarlo después de subir cambios a GitHub, en la consola del servidor:

```bash
cd ~/prueba_sumativa_back3
git pull
```

Y luego se presiona **Reload** en la pestaña **Web**.