from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response

# ==========================================================
# Sesión de la API (Laboratorio 15)
#   POST /api/login/   -> obtain_auth_token de DRF (en config/urls.py)
#   GET  /api/me/      -> datos del usuario autenticado y su perfil (sin contraseña)
#   POST /api/logout/  -> borra el token en el servidor (cerrar sesión de verdad)
# ==========================================================


def perfil_de(usuario):
    """Perfil del panel: administrador, operador o cliente."""
    if usuario.is_staff:
        return 'administrador'
    if usuario.groups.filter(name='Operador').exists():
        return 'operador'
    return 'cliente'


@api_view(['GET'])
def yo(request):
    u = request.user
    # Solo datos públicos del usuario: NUNCA el campo password.
    return Response({'id': u.id, 'username': u.username, 'perfil': perfil_de(u)})


@api_view(['POST'])
def cerrar_sesion(request):
    Token.objects.filter(user=request.user).delete()
    return Response(status=204)
