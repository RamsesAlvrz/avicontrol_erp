from rest_framework.permissions import BasePermission

# ==========================================================
# Permisos por perfil del panel AviControl ERP (Laboratorio 15 - Parte 2)
#   administrador : is_staff = True             -> todo
#   operador      : grupo "Operador"            -> ver y registrar ventas, editar estados
#   cliente       : usuario ligado a un Cliente -> solo sus propias órdenes
# DRF responde 401 si no hay token válido y 403 si el usuario no tiene permiso.
# ==========================================================


def es_operador(usuario):
    return usuario.is_authenticated and usuario.groups.filter(name='Operador').exists()


def es_personal(usuario):
    """Personal de la granja: administrador u operador."""
    return usuario.is_authenticated and (usuario.is_staff or es_operador(usuario))


class EsAdministrador(BasePermission):
    message = 'Solo un administrador puede realizar esta acción.'

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)


class EsPersonal(BasePermission):
    message = 'Solo el personal de la granja (administrador u operador) puede realizar esta acción.'

    def has_permission(self, request, view):
        return es_personal(request.user)
