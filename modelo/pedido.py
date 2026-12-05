from dataclasses import dataclass, field
from enum import Enum


# Enum define un conjunto fijo de estados válidos para evitar errores de texto
# (por ejemplo, escribir "en espera" con minúsculas o con tilde por accidente).
class EstadoPedido(Enum):
    """Estados posibles de un pedido dentro del sistema DomiRuta."""

    EN_ESPERA = "EN_ESPERA"
    ASIGNADO = "ASIGNADO"
    ENTREGADO = "ENTREGADO"
    CANCELADO = "CANCELADO"


@dataclass
class Pedido:
    """Representa un pedido de domicilio asociado a un cliente."""

    id: int                    # Identificador único del pedido
    codigo_cliente: int        # Código del cliente que hizo el pedido
    descripcion: str           # Qué se pidió o detalle del domicilio
    valor: float               # Valor monetario del pedido
    barrio_destino: str        # Barrio hacia donde va el domicilio
    urgente: bool              # True si tiene prioridad urgente, False si es normal
    # field(default=...) hace que todo pedido nuevo inicie en EN_ESPERA
    # si no se especifica otro estado al crearlo.
    estado: EstadoPedido = field(default=EstadoPedido.EN_ESPERA)