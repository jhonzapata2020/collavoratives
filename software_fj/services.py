"""Servicios ofrecidos por Software FJ."""

from __future__ import annotations

from abc import ABC, abstractmethod
from functools import singledispatchmethod

from software_fj.entities import EntidadSistema
from software_fj.exceptions import ServicioError, ServicioNoDisponibleError, ValidationError


class Servicio(EntidadSistema, ABC):
    """Clase abstracta para los servicios de la empresa."""

    def __init__(self, identificador: str, nombre: str, tarifa_base: float, disponible: bool = True) -> None:
        super().__init__(identificador)
        if not nombre or len(nombre.strip()) < 4:
            raise ServicioError("El nombre del servicio debe ser descriptivo.")
        if tarifa_base <= 0:
            raise ServicioError("La tarifa base debe ser mayor que cero.")
        self._nombre = nombre.strip()
        self._tarifa_base = float(tarifa_base)
        self._disponible = disponible

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def tarifa_base(self) -> float:
        return self._tarifa_base

    @property
    def disponible(self) -> bool:
        return self._disponible

    def cambiar_disponibilidad(self, estado: bool) -> None:
        self._disponible = bool(estado)

    def validar_disponibilidad(self) -> None:
        if not self.disponible:
            raise ServicioNoDisponibleError(
                f"El servicio '{self.nombre}' no esta disponible actualmente."
            )

    @abstractmethod
    def calcular_costo(self, duracion: float) -> float:
        """Calcula el costo segun el comportamiento del servicio."""

    @abstractmethod
    def validar_parametros(self, duracion: float) -> None:
        """Valida restricciones especificas del servicio."""

    @singledispatchmethod
    def calcular_total(self, ajuste) -> float:
        raise ServicioError("Tipo de ajuste no soportado para el calculo total.")

    @calcular_total.register(type(None))
    def _(self, ajuste: None) -> float:
        return self.tarifa_base

    @calcular_total.register(float)
    def _(self, ajuste: float) -> float:
        if ajuste < 0 or ajuste > 1:
            raise ValidationError("El descuento debe estar entre 0 y 1.")
        return self.tarifa_base * (1 - ajuste)

    @calcular_total.register(dict)
    def _(self, ajuste: dict) -> float:
        impuesto = float(ajuste.get("impuesto", 0))
        descuento = float(ajuste.get("descuento", 0))
        if impuesto < 0 or descuento < 0:
            raise ValidationError("Impuesto y descuento deben ser positivos.")
        base = self.tarifa_base * (1 - descuento)
        return base * (1 + impuesto)

    def descripcion_detallada(self) -> str:
        estado = "disponible" if self.disponible else "no disponible"
        return f"Servicio[{self.identificador}] {self.nombre} | base={self.tarifa_base:.2f} | {estado}"


class ReservaSala(Servicio):
    """Servicio para reservar salas de reuniones o capacitacion."""

    def __init__(self, identificador: str, nombre: str, tarifa_base: float, capacidad: int, disponible: bool = True) -> None:
        super().__init__(identificador, nombre, tarifa_base, disponible)
        if capacidad < 1:
            raise ServicioError("La capacidad de la sala debe ser al menos 1.")
        self.capacidad = capacidad

    def validar_parametros(self, duracion: float) -> None:
        if duracion <= 0:
            raise ValidationError("La duracion de la reserva de sala debe ser positiva.")
        if duracion > 12:
            raise ValidationError("La duracion maxima para una sala es de 12 horas.")

    def calcular_costo(self, duracion: float) -> float:
        self.validar_disponibilidad()
        self.validar_parametros(duracion)
        return self.tarifa_base * duracion

    def descripcion_detallada(self) -> str:
        return f"{super().descripcion_detallada()} | capacidad={self.capacidad}"


class AlquilerEquipo(Servicio):
    """Servicio de alquiler de equipos tecnologicos."""

    def __init__(self, identificador: str, nombre: str, tarifa_base: float, deposito: float, disponible: bool = True) -> None:
        super().__init__(identificador, nombre, tarifa_base, disponible)
        if deposito < 0:
            raise ServicioError("El deposito no puede ser negativo.")
        self.deposito = float(deposito)

    def validar_parametros(self, duracion: float) -> None:
        if duracion <= 0:
            raise ValidationError("La duracion del alquiler debe ser positiva.")
        if duracion > 30:
            raise ValidationError("El alquiler de equipos no puede superar 30 dias.")

    def calcular_costo(self, duracion: float) -> float:
        self.validar_disponibilidad()
        self.validar_parametros(duracion)
        return (self.tarifa_base * duracion) + self.deposito

    def descripcion_detallada(self) -> str:
        return f"{super().descripcion_detallada()} | deposito={self.deposito:.2f}"


class AsesoriaEspecializada(Servicio):
    """Servicio de asesoria profesional especializada."""

    def __init__(self, identificador: str, nombre: str, tarifa_base: float, nivel_experiencia: str, disponible: bool = True) -> None:
        super().__init__(identificador, nombre, tarifa_base, disponible)
        niveles_validos = {"junior": 1.0, "senior": 1.4, "experto": 1.8}
        nivel_normalizado = nivel_experiencia.strip().lower()
        if nivel_normalizado not in niveles_validos:
            raise ServicioError("El nivel de experiencia no es valido.")
        self.nivel_experiencia = nivel_normalizado
        self.factor_experiencia = niveles_validos[nivel_normalizado]

    def validar_parametros(self, duracion: float) -> None:
        if duracion < 1:
            raise ValidationError("La asesoria debe durar al menos una hora.")
        if duracion > 8:
            raise ValidationError("La asesoria no puede superar 8 horas por reserva.")

    def calcular_costo(self, duracion: float) -> float:
        self.validar_disponibilidad()
        self.validar_parametros(duracion)
        return self.tarifa_base * duracion * self.factor_experiencia

    def descripcion_detallada(self) -> str:
        return f"{super().descripcion_detallada()} | nivel={self.nivel_experiencia}"

