from dataclasses import dataclass


# @dataclass evita que tengamos que escribir manualmente el método __init__
# (el constructor que asigna los valores al crear un Cliente).
@dataclass
class Cliente:
    """Representa un cliente de DomiRuta identificado por su código."""

    codigo: int      # Llave única del cliente (se usará luego en tabla hash y árbol)
    nombre: str      # Nombre completo del cliente
    telefono: str    # Teléfono de contacto
    barrio: str      # Barrio donde vive el cliente

    def __lt__(self, otro: object) -> bool:
        """Permite usar '<' para ordenar clientes según su código."""
        # Si comparamos con algo que no es un Cliente, devolvemos NotImplemented
        # para que Python maneje la comparación adecuadamente.
        if not isinstance(otro, Cliente):
            return NotImplemented
        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        """Permite usar '==' para saber si dos clientes tienen el mismo código."""
        if not isinstance(otro, Cliente):
            return NotImplemented
        return self.codigo == otro.codigo