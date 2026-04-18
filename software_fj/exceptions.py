"""Excepciones personalizadas del sistema."""


class SoftwareFJError(Exception):
    """Excepcion base del sistema."""


class ValidationError(SoftwareFJError):
    """Se lanza cuando un dato no cumple las reglas del negocio."""


class ClienteError(SoftwareFJError):
    """Errores relacionados con clientes."""


class ServicioError(SoftwareFJError):
    """Errores relacionados con servicios."""


class ServicioNoDisponibleError(ServicioError):
    """Se lanza cuando el servicio no se puede reservar."""


class ReservaError(SoftwareFJError):
    """Errores relacionados con reservas."""


class OperacionNoPermitidaError(ReservaError):
    """Se lanza cuando la operacion solicitada no esta permitida."""

