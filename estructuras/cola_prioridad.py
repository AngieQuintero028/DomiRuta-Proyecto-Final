from typing import Generic, TypeVar
from estructuras.cola import cola

T = TypeVar("T")

class ColaPrioridad(Generic[T]): # Cola donde los urgentes salen primeros y se respeta el orden de llegada (FIFO)
    """
    Cola de prioridad implementada 
    con dos colas internas: urgentes y normales
    
    """

    def __init__(self) -> None: # Constructor de la cola de prioridad
        self._urgentes: cola[T] = cola() #Fila exclusiva para elementos urgentes (FIFO entre ellos)
        self._normales: cola[T] = cola() #Fila exclusiva para elementos normales (FIFO entre ellos)

    def esta_vacia(self) -> bool: # Indica si hay elementos pendientes en ninguna de las dos colas
        return self._urgentes.esta_vacia() and self._normales.esta_vacia() # Solo esta vacia si ambas lo estan

    def __len__(self) -> int: # Permite usar len(Objeto) para conocer el total de elementos
        return len(self._urgentes) + len(self._normales) # Suma los elementos urgentes y normales

    def encolar(self, dato: T, urgente: bool = False) -> None: #Agrega un elemento segun su prioridad
        if urgente: # Si el elemento es urgente
            self._urgentes.encolar(dato) # Se envia al final de la cola de urgentes
        else:
            self._normales.encolar(dato) # Se envia al final de la cola de normales

    def desencolar(self) -> T: # Extrae y devuelve el siguiente elemento a atender
        if not self._urgentes.desencolar(): # Primero verificamos si hay elementos urgentes pendientes
            return self._urgentes.desencolar() # Sale el urgente que llego primero
        if not self._normales.esta_vacia(): # Si no hay urgentes, pasamos a la cola de los normales
            return self._normales.desencolar() # Sale el normal que llego primero
        raise IndexError("No se puede desencolar una cola de prioridad vacia") # Error si ambas estan vacias

    def ver_siguiente(self) -> T: # consulta el proximo elemento en salir sin eliminarlo
        if not self._urgentes.esta_vacia(): # Si hay urgentes, el proximo en salir esta ahi
            return self._urgentes.frente() # Retornamos el frente de urgentes sin sacarlo
        if not self._normales.esta_vacia(): # Si no hay urgentes, miramos la cola de normales
            return self._normales.frente() # Retornamos el frente de normales sin sacarlo
        raise IndexError("La cola de prioridad esta vacia") # Error si no hay elementos