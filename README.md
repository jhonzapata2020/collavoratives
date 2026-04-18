# Sistema Integral de Gestion - Software FJ

Proyecto en Python para la Fase 4 del curso de Programacion de la UNAD. La solucion es orientada a objetos, no usa base de datos y trabaja con objetos en memoria, listas internas y un archivo de logs.

## Requisitos cubiertos

- Clase abstracta `EntidadSistema`.
- Clase `Cliente` con encapsulacion y validaciones robustas.
- Clase abstracta `Servicio` y tres clases derivadas:
  - `ReservaSala`
  - `AlquilerEquipo`
  - `AsesoriaEspecializada`
- Clase `Reserva` con confirmacion, cancelacion y procesamiento.
- Polimorfismo por sobrescritura de `calcular_costo`, `validar_parametros` y `descripcion_detallada`.
- Variantes de calculo usando `calcular_total(...)` con `None`, `float` y `dict`.
- Manejo avanzado de excepciones:
  - excepciones personalizadas
  - `try/except`
  - `try/except/else`
  - `try/except/finally`
  - encadenamiento de excepciones con `raise ... from ...`
- Registro de eventos y errores en `logs/software_fj.log`.
- Simulacion de mas de 10 operaciones validas e invalidas sin detener la ejecucion.

## Ejecucion

Desde esta carpeta:

```powershell
python main.py
```

## Estructura

- `main.py`: ejecuta la simulacion completa.
- `software_fj/exceptions.py`: jerarquia de excepciones personalizadas.
- `software_fj/logger.py`: logger centralizado.
- `software_fj/entities.py`: entidad abstracta y clase cliente.
- `software_fj/services.py`: servicio abstracto y servicios derivados.
- `software_fj/reservation.py`: clase reserva.
- `software_fj/manager.py`: coordinador con listas internas.
- `logs/software_fj.log`: archivo generado con eventos y errores.
