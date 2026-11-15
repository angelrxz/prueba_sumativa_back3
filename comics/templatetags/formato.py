from django import template

register = template.Library()


def formato_pesos(valor):
    """Convierte 12990 en '$12.990' (pesos chilenos)."""
    try:
        valor = int(valor)
    except (TypeError, ValueError):
        return valor
    # Python separa miles con coma; la cambiamos por punto
    return '$' + f'{valor:,}'.replace(',', '.')


# Permite usarlo en las plantillas así: {{ comic.precio|pesos }}
register.filter('pesos', formato_pesos)
