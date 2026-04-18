"""Punto de entrada para ejecutar la simulacion del sistema Software FJ."""

from __future__ import annotations

from software_fj.entities import Cliente
from software_fj.exceptions import SoftwareFJError
from software_fj.logger import LOGGER, LOG_FILE
from software_fj.manager import SistemaGestion
from software_fj.services import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


def ejecutar_operacion(nombre: str, accion) -> None:
    print(f"\n--- {nombre} ---")
    try:
        resultado = accion()
    except SoftwareFJError as error:
        SISTEMA.registrar_error(nombre, error)
        print(f"Error controlado: {error}")
    except Exception as error:  # noqa: BLE001
        SISTEMA.registrar_error(nombre, error)
        print(f"Error inesperado controlado: {error}")
    else:
        if resultado is not None:
            print(resultado)
        print("Operacion completada.")
    finally:
        print("Sistema activo y listo para continuar.")


def registrar_cliente_seguro(identificador: str, nombre: str, correo: str, telefono: str) -> str:
    try:
        cliente = Cliente(identificador, nombre, correo, telefono)
    except Exception as error:  # noqa: BLE001
        raise SoftwareFJError(
            f"No fue posible construir el cliente {identificador}."
        ) from error
    else:
        SISTEMA.registrar_cliente(cliente)
        return cliente.descripcion_detallada()


def registrar_servicio_seguro(servicio) -> str:
    SISTEMA.registrar_servicio(servicio)
    return servicio.descripcion_detallada()


def mostrar_ajustes_servicio() -> str:
    servicio = SISTEMA.buscar_servicio("ASE-01")
    base = servicio.calcular_total(None)
    descuento = servicio.calcular_total(0.10)
    impuesto = servicio.calcular_total({"descuento": 0.05, "impuesto": 0.19})
    return (
        "Sobrecarga/variantes de calculo -> "
        f"base={base:.2f}, descuento={descuento:.2f}, impuesto={impuesto:.2f}"
    )


def main() -> None:
    print("SIMULACION DEL SISTEMA INTEGRAL SOFTWARE FJ")

    operaciones = [
        ("Registro cliente valido 1", lambda: registrar_cliente_seguro("CLI-001", "Ana Torres", "ana@correo.com", "3001234567")),
        ("Registro cliente valido 2", lambda: registrar_cliente_seguro("CLI-002", "Luis Perez", "luis@correo.com", "6012345678")),
        ("Registro cliente invalido", lambda: registrar_cliente_seguro("CLI-003", "Li", "correoinvalido", "123")),
        ("Registro cliente duplicado", lambda: registrar_cliente_seguro("CLI-001", "Ana Repetida", "ana2@correo.com", "3009999999")),
        ("Registro sala", lambda: registrar_servicio_seguro(ReservaSala("SAL-01", "Sala Ejecutiva", 120000, 12))),
        ("Registro equipo", lambda: registrar_servicio_seguro(AlquilerEquipo("EQP-01", "Proyector 4K", 80000, 50000))),
        ("Registro asesoria", lambda: registrar_servicio_seguro(AsesoriaEspecializada("ASE-01", "Asesoria en Arquitectura", 150000, "senior"))),
        ("Registro servicio invalido", lambda: registrar_servicio_seguro(AsesoriaEspecializada("ASE-02", "IA", -10, "guru"))),
        ("Calculo sobrecargado", mostrar_ajustes_servicio),
        ("Crear reserva valida", lambda: SISTEMA.crear_reserva("RES-001", "CLI-001", "SAL-01", 4).descripcion()),
        ("Procesar reserva valida", lambda: f"Total procesado: {SISTEMA.procesar_reserva('RES-001'):.2f}"),
        ("Crear reserva con cliente inexistente", lambda: SISTEMA.crear_reserva("RES-002", "CLI-999", "EQP-01", 2).descripcion()),
        ("Crear reserva con duracion invalida", lambda: SISTEMA.crear_reserva("RES-003", "CLI-002", "ASE-01", -1).descripcion()),
        ("Crear reserva para servicio no disponible", crear_reserva_servicio_no_disponible),
        ("Cancelar reserva procesada", lambda: SISTEMA.cancelar_reserva("RES-001", "El cliente cambio de opinion")),
        ("Crear y cancelar reserva pendiente", crear_y_cancelar_reserva),
    ]

    for nombre, accion in operaciones:
        ejecutar_operacion(nombre, accion)

    print("\nRESUMEN FINAL")
    print(SISTEMA.resumen())
    print(f"Log generado en: {LOG_FILE}")
    LOGGER.info("Simulacion finalizada. %s", SISTEMA.resumen())


def crear_reserva_servicio_no_disponible() -> str:
    servicio = SISTEMA.buscar_servicio("EQP-01")
    servicio.cambiar_disponibilidad(False)
    SISTEMA.crear_reserva("RES-004", "CLI-002", "EQP-01", 3)
    SISTEMA.procesar_reserva("RES-004")
    return "Reserva no disponible procesada"


def crear_y_cancelar_reserva() -> str:
    reserva = SISTEMA.crear_reserva("RES-005", "CLI-002", "ASE-01", 2)
    SISTEMA.cancelar_reserva("RES-005", "Cambio de agenda del cliente")
    return SISTEMA.buscar_reserva("RES-005").descripcion()


SISTEMA = SistemaGestion()


if __name__ == "__main__":
    main()
