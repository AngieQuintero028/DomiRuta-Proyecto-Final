from typing import Generic, Optional, TypeVar
from estructuras.arbol_bst import ArbolBST
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import tablahash

K = TypeVar("K")
V = TypeVar("V")


class DirectorioClientes(Generic[K, V]):
    """Combina TablaHash para acceso rápido y ArbolBST para consultas ordenadas."""

    def __init__(self) -> None:
        self._por_clave: tablahash[K, V] = tablahash()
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

    def eliminar_cliente(self, clave: K) -> bool:
        if not self._por_clave.contiene(clave):
            return False
        self._por_clave.eliminar(clave)
        return self._ordenado.eliminar(clave)

    def listar_ordenado(self) -> ListaEnlazada[V]:
        pares = self._ordenado.recorrido_inorden()
        resultado: ListaEnlazada[V] = ListaEnlazada()
        actual = pares.cabeza
        while actual is not None:
            resultado.insertar_final(actual.dato.valor)
            actual = actual.siguiente
        return resultado

    def buscar_por_rango(self, minimo: K, maximo: K) -> ListaEnlazada[V]:
        pares = self._ordenado.buscar_rango(minimo, maximo)
        resultado: ListaEnlazada[V] = ListaEnlazada()
        actual = pares.cabeza
        while actual is not None:
            resultado.insertar_final(actual.dato.valor)
            actual = actual.siguiente
        return resultado