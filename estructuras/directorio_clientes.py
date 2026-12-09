from typing import Generic, List, Optional, Tuple, TypeVar
from estructuras.arbol_bst import ArbolBST
from estructuras.tabla_hash import TablaHash

K = TypeVar("K")
V = TypeVar("V")


class DirectorioClientes(Generic[K, V]):
    """Combina TablaHash para acceso rápido y ArbolBST para consultas ordenadas."""

    def __init__(self) -> None:
        self._por_clave: TablaHash[K, V] = TablaHash()
        self._ordenado: ArbolBST[K, V] = ArbolBST()

    def esta_vacio(self) -> bool:
        return self._por_clave.esta_vacia()

    def __len__(self) -> int:
        return len(self._por_clave)

    def registrar_cliente(self, clave: K, cliente: V) -> None:
        # Mantiene ambas estructuras sincronizadas al registrar o actualizar
        self._por_clave.insertar(clave, cliente)
        self._ordenado.insertar(clave, cliente)

    def buscar_cliente(self, clave: K) -> Optional[V]:
        if not self._por_clave.contiene(clave):
            return None
        return self._por_clave.obtener(clave)

    def listar_ordenado(self) -> List[Tuple[K, V]]:
        return self._ordenado.recorrido_inorden()

    def buscar_por_rango(self, minimo: K, maximo: K) -> List[Tuple[K, V]]:
        return self._ordenado.buscar_rango(minimo, maximo)