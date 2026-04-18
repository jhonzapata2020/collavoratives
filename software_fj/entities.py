"""Entidades principales del dominio."""

from __future__ import annotations

from abc import ABC, abstractmethod

from software_fj.exceptions import ClienteError, ValidationError


class EntidadSistema(ABC):
    """Entidad base abstracta para todos los objetos principales."""

    def __init__(self, identificador: str) -> None:
        if not identificador or not identificador.strip():
            raise ValidationError("El identificador no puede estar vacio.")
        self._identificador = identificador.strip()

    @property
    def identificador(self) -> str:
        return self._identificador

    @abstractmethod
    def descripcion_detallada(self) -> str:
        """Retorna una descripcion legible de la entidad."""


class Cliente(EntidadSistema):
    """Representa un cliente con validaciones y encapsulacion."""

    def __init__(self, identificador: str, nombre: str, correo: str, telefono: str) -> None:
        super().__init__(identificador)
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str) -> None:
        if not value or len(value.strip()) < 3:
            raise ClienteError("El nombre del cliente debe tener al menos 3 caracteres.")
        self._nombre = value.strip().title()

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, value: str) -> None:
        if not value or "@" not in value or "." not in value.split("@")[-1]:
            raise ClienteError("El correo electronico no tiene un formato valido.")
        self._correo = value.strip().lower()

    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, value: str) -> None:
        digits = "".join(char for char in value if char.isdigit())
        if len(digits) < 7:
            raise ClienteError("El telefono debe contener al menos 7 digitos.")
        self._telefono = digits

    def descripcion_detallada(self) -> str:
        return (
            f"Cliente[{self.identificador}] {self.nombre} | "
            f"correo={self.correo} | telefono={self.telefono}"
        )

