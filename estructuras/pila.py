from typing import Generic, Optional, TypeVar
from estructuras.nodo import nodo

T = TypeVar("T")

class pila(Generic[T]): # Clase Pila LIFO implementada con nodos enlazados
    """
    Pila LIFO (ultimo en entrar, primero en salir)

    """

    def __init__(self) -> None: # Constructor: inicializa una pila vacia
        self._cima = None # Apunta al nodo superior: empieza en None porque esta vacia
        self._tamano = 0 # Lleva la cuenta de cuantos elemetnos hay en la pila

    def esta_vacia(self) -> bool: # Indica si la pila no tiene elementos
        return self._cima is None # Retorna True si no hay nodo en la cima

    def __len__(self) -> int: # Permite usa len(Pila para consultar la cantidad de elementos)
        return self._tamano # Devuelve el contador de elementos apilados

    def apilar(self, dato: T) -> None: # Inserta un elemento nuevo en la cima de la pila
        nuevo_nodo = nodo(dato) # Creamos el nodo que contendra el dato
        nuevo_nodo.siguiente = self._cima # El nuevo nodo apunta hacia la antigua cima
        self._cima = nuevo_nodo # actualizamos _cima para que sea el nuevo nodo
        self._tamano += 1 # Incrementamos en 1 el tamano de la pila

    def cima(self) -> T: # Devuelve el elemento en la cima sin eliminarlo
        if self.esta_vacia(): # Si la pila no tiene elementos
            raise IndexError ("La pila esta vacia")
        return self._cima.dato # Retornamos el dato guardado en el nodo de la cima

    def desapilar(self)-> T: # Extrae y devuelve el elemento en la cima de la pila
        if self.esta_vacia(): # Si la pila esta vacia
            raise IndexError("No se puede desapilar una pila vacia")
        dato_extraido = self._cima.dato
        self._cima = self._cima.siguiente
        self._tamano -= 1 #Disminuimos en 1 el tamano de la pila
        return dato_extraido # Retornamos el dato extraido