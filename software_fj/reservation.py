"""Modelo de reservas del sistema."""

from __future__ import annotations

from dataclasses import dataclass, field

from software_fj.entities import Cliente
from software_fj.exceptions import OperacionNoPermitidaError, ReservaError, ValidationError
from software_fj.services import Servicio


ESTADOS_VALIDOS = {"pendiente", "confirmada", "cancelada", "procesada"}


@dataclass
class Reserva:
    """Relaciona a un cliente con un servicio durante una duracion."""

    codigo: str
    cliente: Cliente
    servicio: Servicio
    duracion: float
    estado: str = field(default="pendiente")
    costo_total: float = field(default=0.0, init=False)

    def __post_init__(self) -> None:
        if not self.codigo.strip():
            raise ValidationError("El codigo de la reserva no puede estar vacio.")
        if self.duracion <= 0:
            raise ValidationError("La duracion de la reserva debe ser positiva.")
        if self.estado not in ESTADOS_VALIDOS:
            raise ValidationError("El estado inicial de la reserva es invalido.")

    def confirmar(self) -> None:
        if self.estado != "pendiente":
            raise OperacionNoPermitidaError(
                "Solo las reservas pendientes pueden confirmarse."
            )
        self.estado = "confirmada"

    def cancelar(self, motivo: str) -> None:
        if self.estado == "procesada":
            raise OperacionNoPermitidaError(
                "No se puede cancelar una reserva ya procesada."
            )
        if not motivo.strip():
            raise ValidationError("Debe indicar un motivo de cancelacion.")
        self.estado = "cancelada"

    def procesar(self) -> float:
        if self.estado == "cancelada":
            raise OperacionNoPermitidaError(
                "No se puede procesar una reserva cancelada."
            )
        if self.estado == "pendiente":
            self.confirmar()
        try:
            self.costo_total = self.servicio.calcular_costo(self.duracion)
        except Exception as error:  # noqa: BLE001
            raise ReservaError(
                f"No fue posible procesar la reserva {self.codigo}."
            ) from error
        else:
            self.estado = "procesada"
            return self.costo_total
        finally:
            self.duracion = round(self.duracion, 2)

    def descripcion(self) -> str:
        return (
            f"Reserva[{self.codigo}] cliente={self.cliente.nombre} "
            f"servicio={self.servicio.nombre} duracion={self.duracion} "
            f"estado={self.estado} costo={self.costo_total:.2f}"
        )

