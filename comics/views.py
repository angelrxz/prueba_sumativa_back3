from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegistroForm, ReservaForm
from .models import Comic, Editorial, Reserva
from django.contrib.auth.views import redirect_to_login


def inicio(request):
    # Solo los cómics marcados como disponibles
    comics = Comic.objects.filter(disponible=True)

    # Datos que llegan por la URL, por ejemplo: /?q=batman&editorial=2
    texto = request.GET.get('q', '')
    editorial_id = request.GET.get('editorial', '')

    if texto:
        comics = comics.filter(titulo__icontains=texto)
    # Solo se filtra si llega un número: con ?editorial=abc antes salía error 500
    if editorial_id.isdigit():
        comics = comics.filter(editorial_id=editorial_id)

    contexto = {
        'comics': comics,
        'editoriales': Editorial.objects.all(),
        'texto': texto,
        'editorial_id': editorial_id,
    }
    return render(request, 'comics/inicio.html', contexto)


def detalle(request, id):
    # Si el cómic no existe o no está disponible, responde error 404
    comic = get_object_or_404(Comic, id=id, disponible=True)

    if request.method == 'POST' and comic.stock > 0:
    # Para reservar hay que iniciar sesión; al entrar, vuelve a este cómic
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        form = ReservaForm(request.POST, comic=comic)
        
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.comic = comic
            # La reserva queda a nombre de la cuenta que inició sesión
            reserva.usuario = request.user
            reserva.nombre = request.user.get_full_name() or request.user.username
            reserva.correo = request.user.email
            reserva.save()
            

            # Descontamos del stock lo que se reservó
            comic.stock -= reserva.cantidad
            comic.save()

            # Redirigimos al comprobante: si la persona recarga esa página,
            # solo se vuelve a mostrar (GET) y no se crea otra reserva
            return redirect('comprobante', codigo=reserva.codigo)
    else:
        form = ReservaForm(comic=comic)

    return render(request, 'comics/detalle.html', {'comic': comic, 'form': form})


@login_required
def comprobante(request, codigo):
    # Solo se busca entre las reservas de la cuenta que inició sesión:
    # si el código es de otra cuenta, responde 404
    reserva = get_object_or_404(Reserva, codigo=codigo, usuario=request.user)
    return render(request, 'comics/comprobante.html', {'reserva': reserva})


@login_required
def mis_reservas(request):
    # Solo las reservas de esta cuenta, de la más reciente a la más antigua
    reservas = request.user.reservas.select_related('comic').order_by('-fecha')
    return render(request, 'comics/mis_reservas.html', {'reservas': reservas})




def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            # Después de crear la cuenta, la persona queda con la sesión iniciada
            login(request, usuario)
            return redirect('inicio')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})