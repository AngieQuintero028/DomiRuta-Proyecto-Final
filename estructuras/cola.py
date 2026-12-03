from typing import Generic, Optional, TypeVar 
from estructuras.nodo import nodo

T = TypeVar("T") # Definimos T como un tipo comodin para que la cola guarde cualquier dato

class cola(Generic[T]):
    """Cola FIFO (primero en entrar, primero en salir) implementada con nodos enlazados."""

    def __init__(self) -> None: # Constructor: se ejecuta cuando creamos una nueva cola()
        self._frente: Optional[nodo[T]] = None # Apunta al primer nodo (el proximo en salir); empieza vacio
        self._final: Optional[nodo[T]] = None # Apunta al ultimo nodo (donde entran los nuevos) ; empieza vacio
        self._tamano: int = 0 # Lleva la cuenta de cuantos elementos hay en la cola

    def esta_vacia(self) -> bool: # Revisa si la cola no tiene elementos
        # 0(1): Retorna True si no hay nodo al frente
        return self._frente is None # Si _frente es None, la cola esta vacia

    def __len__(self) -> int: # Permite usar len(cola) para saber el tamano
        # 0(1): Retorna la cantidad de elementos en la cola
        return self._tamano # Devuelve el contador interno

    def encolar(self, dato: T) -> None: # Agrega un elemento nuevo al final de la cola
        #0(1): Inserta al final usando la referencia _final
        nuevo_nodo = nodo(dato) # Creamos el nodo que guardara el dato
        if self.esta_vacia():
            self._frente = nuevo_nodo # El nuevo nodo queda al frente
            self._final = nuevo_nodo # y tambien es el final
        else:
            self._final.siguiente = nuevo_nodo # El ultimo nodo actual apunta al nuevo
            self._final = nuevo_nodo # actualizamos _final para que sea el nuevo ultimo nodo
        self._tamano += 1  # Aumentamos en 1 el tamano de la cola

    def frente(self) -> T:  # Devuelve el primer elemento de la cola sin eliminarlo
        # 0(1): Consulta el dato en _frente
        if self.esta_vacia(): # Si no hay elementos en la cola
            raise IndexError("La cola esta vacia")
        return self._frente.dato # Devolvemos el dato del primer nodo

    def desencolar(self) -> T: # Saca y devuelve el primer elemento de la cola (el que llego de primero)
        # 0(1): Elimina y retorna el elemento en _frente
        if self.esta_vacia():
            raise IndexError("No se puede desencolar una cola vacia")
        dato_extraido = self._frente.dato # Guardamos el dato del nodo que va a salir
        self._frente = self._frente.siguiente # El siguiente nodo pasa a ser el nuevo fren
        if self._frente is None:
            self._final = None
        self._tamano -= 1  # Restamos 1 al tamano de la cola
        return dato_extraido # Devolvemos el dato que sacamos
        
