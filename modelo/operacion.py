from dataclasses import dataclass
from typing import Any


# Esta clase guarda un "registro" de lo que hizo el operador (crear, cancelar, etc.)
# para poder meterlo en una Pila y deshacerlo después si hace falta.
@dataclass
class Operacion:
    """Representa una operación realizada para permitir deshacerla con una pila."""

    tipo: str            # Tipo de acción (ej. "CREAR_PEDIDO", "CANCELAR_PEDIDO")
    dato_afectado: Any   # Objeto o dato que cambió (Any = puede ser de cualquier tipo)
    estado_anterior: Any # Cómo estaba antes de la acción, para poder restaurarlo