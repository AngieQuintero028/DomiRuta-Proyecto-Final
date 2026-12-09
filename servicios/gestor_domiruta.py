from typing import Any, Generic, Optional, TypeVar # Importamos tipos para hacer la clase flexible y tipada
from estructuras.cola_prioridad import ColaPrioridad # Usamos ColaPrioridad para atender urgentes primero
from estructuras.pila import pila  # Usamos Pila para guardar operaciones y permitir deshacer
from estructuras.tabla_hash import tablahash # Usamos TablaHash para búsquedas rápidas por clave

T = TypeVar("T")  # Tipo genérico para elementos en el gestor (por ejemplo, pedidos o registros)


class GestorDomiRuta(Generic[T]):  # Clase coordinadora que conecta las estructuras de la Fase 2
    """Servicio central que coordina registros rápidos, cola de prioridad e historial de operaciones."""

    def __init__(self) -> None:  # Constructor del gestor
        self._registros: tablahash[str, T] = tablahash()  # Tabla hash para buscar/guardar por código en O(1) promedio
        self._pendientes: ColaPrioridad[T] = ColaPrioridad()  # Cola de prioridad para elementos urgentes y normales
        self._historial: pila[dict[str, Any]] = pila()  # Pila LIFO para registrar acciones realizadas

    def registrar_elemento(self, codigo: str, elemento: T, urgente: bool = False, encolar_pendiente: bool = True) -> None:
        # Guarda el elemento en la tabla hash y opcionalmente lo envía a la cola de prioridad
        self._registros.insertar(codigo, elemento)  # Inserta o actualiza el elemento usando su código como clave
        if encolar_pendiente:  # Si el elemento debe entrar a la fila de atención
            self._pendientes.encolar(elemento, urgente=urgente)  # Lo envía a urgentes o normales según corresponda
        self._historial.apilar({  # Registramos la operación en la pila para tener trazabilidad
            "accion": "registrar",  # Tipo de acción ejecutada
            "codigo": codigo,  # Clave o código del elemento afectado
            "urgente": urgente,  # Indica si entró como urgente
        })

    def buscar_por_codigo(self, codigo: str) -> Optional[T]:  # Busca un elemento por código de forma rápida
        if not self._registros.contiene(codigo):  # Verificamos si el código existe en la tabla hash
            return None  # Si no existe, devolvemos None en lugar de romper el flujo
        return self._registros.obtener(codigo)  # Devolvemos el elemento encontrado

    def atender_siguiente(self) -> T:  # Extrae y devuelve el siguiente elemento según prioridad y orden de llegada
        elemento = self._pendientes.desencolar()  # Saca primero urgentes (FIFO) y luego normales (FIFO)
        self._historial.apilar({  # Guardamos en la pila que se atendió un elemento
            "accion": "atender",  # Nombre de la operación
            "elemento": elemento,  # Referencia o dato atendido
        })
        return elemento  # Retornamos el elemento que se va a atender

    def ultima_operacion(self) -> Optional[dict[str, Any]]:  # Consulta la última operación registrada sin sacarla
        if self._historial.esta_vacia():  # Si no hay operaciones registradas aún
            return None  # Retornamos None
        return self._historial.cima()  # Miramos la cima de la pila sin desapilar