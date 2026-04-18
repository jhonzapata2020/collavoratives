"""Coordinador principal del sistema."""

from __future__ import annotations

from software_fj.entities import Cliente
from software_fj.exceptions import ClienteError, ReservaError, ServicioError, ValidationError
from software_fj.logger import LOGGER
from software_fj.reservation import Reserva
from software_fj.services import Servicio


class SistemaGestion:
    """Administra listas internas de clientes, servicios y reservas."""

    def __init__(self) -> None:
        self._clientes: list[Cliente] = []
        self._servicios: list[Servicio] = []
        self._reservas: list[Reserva] = []

    @property
    def clientes(self) -> tuple[Cliente, ...]:
        return tuple(self._clientes)

    @property
    def servicios(self) -> tuple[Servicio, ...]:
        return tuple(self._servicios)

    @property
    def reservas(self) -> tuple[Reserva, ...]:
        return tuple(self._reservas)

    def registrar_cliente(self, cliente: Cliente) -> None:
        if any(saved.identificador == cliente.identificador for saved in self._clientes):
            raise ClienteError(
                f"Ya existe un cliente con identificador {cliente.identificador}."
            )
        self._clientes.append(cliente)
        LOGGER.info("Cliente registrado: %s", cliente.descripcion_detallada())

    def registrar_servicio(self, servicio: Servicio) -> None:
        if any(saved.identificador == servicio.identificador for saved in self._servicios):
            raise ServicioError(
                f"Ya existe un servicio con identificador {servicio.identificador}."
            )
        self._servicios.append(servicio)
        LOGGER.info("Servicio registrado: %s", servicio.descripcion_detallada())

    def crear_reserva(self, codigo: str, cliente_id: str, servicio_id: str, duracion: float) -> Reserva:
        cliente = self.buscar_cliente(cliente_id)
        servicio = self.buscar_servicio(servicio_id)
        reserva = Reserva(codigo=codigo, cliente=cliente, servicio=servicio, duracion=duracion)
        self._reservas.append(reserva)
        LOGGER.info("Reserva creada: %s", reserva.descripcion())
        return reserva

    def buscar_cliente(self, cliente_id: str) -> Cliente:
        try:
            return next(cliente for cliente in self._clientes if cliente.identificador == cliente_id)
        except StopIteration as error:
            raise ClienteError(f"No existe el cliente {cliente_id}.") from error

    def buscar_servicio(self, servicio_id: str) -> Servicio:
        try:
            return next(servicio for servicio in self._servicios if servicio.identificador == servicio_id)
        except StopIteration as error:
            raise ServicioError(f"No existe el servicio {servicio_id}.") from error

    def procesar_reserva(self, codigo: str) -> float:
        reserva = self.buscar_reserva(codigo)
        total = reserva.procesar()
        LOGGER.info("Reserva procesada: %s", reserva.descripcion())
        return total

    def cancelar_reserva(self, codigo: str, motivo: str) -> None:
        reserva = self.buscar_reserva(codigo)
        reserva.cancelar(motivo)
        LOGGER.info("Reserva cancelada: %s | motivo=%s", reserva.descripcion(), motivo)

    def buscar_reserva(self, codigo: str) -> Reserva:
        try:
            return next(reserva for reserva in self._reservas if reserva.codigo == codigo)
        except StopIteration as error:
            raise ReservaError(f"No existe la reserva {codigo}.") from error

    def resumen(self) -> str:
        return (
            f"Clientes={len(self._clientes)} | "
            f"Servicios={len(self._servicios)} | "
            f"Reservas={len(self._reservas)}"
        )

    def registrar_error(self, operacion: str, error: Exception) -> None:
        if not operacion.strip():
            raise ValidationError("La operacion del log no puede estar vacia.")
        LOGGER.error("%s | %s: %s", operacion, type(error).__name__, error, exc_info=error)

