from typing import Optional # Importamos Optional para indicar que un nodo puede ser None
from estructuras.nodo import nodo # Importamos nuestra clase nodo

def sumar_valores(nodo: Optional[nodo]) -> float: #Recibe un nodo o None y devuelve la suma total
    # Recursion lineal: La llamada recursiva se usa dentro de una suma antes de retornar
    
    """
    CASO BASE
    Si ya no hay mas nodos (llegamos al final de la lista), devolvemos 0.0 porque no hay mas valores por sumar

    """
    if nodo is None:
        return 0.0

    """
    CASO RECURSIVO
    Tomamos el valor del dato de este nodo y sumamos lo que devuelve el resto de la lista

    """
    return float(nodo.dato.valor) + sumar_valores(nodo.siguiente) # type: ignore [cite: 20, 22]

def contar_urgentes(nodo: Optional[nodo]) -> int: # Recibe un nodo o None y devuelve la cantidad de urgentes
    #Recursion lineal: cada llamada suma 0 o 1 al resultado de llamar a la funcion con nodo.siguiente
    if nodo is None: # CASO BASE: si no hay mas nodos por revisar
        return 0 # Devolvemos 0 porque no hay mas pedidos urgentes aqui

    # Caso Recursivo: revisamos si este pedido es urgente y sumamos lo que cuenten los demas nodos
    if nodo.dato.urgente:
        es_urgente = 1
    else:
        es_urgente = 0
    return es_urgente + contar_urgentes(nodo.siguiente)

def buscar_recursivo(nodo, dato)-> bool: # Busca un dato en la lista sin usar ciclos
    #Recursion lineal: hace una llamada recursiva en cada paso hasta encontrar el dato o llegar a None
    if nodo is None: # CASO BASE 1: si llegamos al final y no encontramos el dato
        return False # Devolvemos false poruqe el dato no esta en la lista

    if nodo.dato == dato: # CASO BASE 2: si el dato de este nodo es el que estamos buscando
        return True # Devolvemos True porque si lo encontramos

    # CASO RECURSIVO: como no era a este nodo y aun quedan nodos, seguimos buscando en el siguiente
    return buscar_recursivo(nodo.siguiente, dato)

def invertir_lista(nodo: Optional[nodo]): #Invierte la lista y retorna la nueva cabeza
    # Recursion lineal: primero invierte el resto de la lista y luego acomoda el enlace de este nodo
    if nodo is None or nodo.siguiente is None: # CASO BASE: lista vacia o un solo nodo (ya esta invertida)
        return nodo # Retornamos ese nodo porque sera la nueva cabeza

    # CASO RECURSIVO: invertimos todo lo que viene despues de este nodo
    nueva_cabeza = invertir_lista(nodo.siguiente) # Guardamos el ultimo nodo como nueva cabeza
    nodo.siguiente.siguiente = nodo # Hacemos que el siguiente nodo apunte hacia atras (a este nodo)
    nodo.siguiente = None # Cortamos el enlace viejo hacia adelante para evitar un ciclo infinito
    return nueva_cabeza # Devolvemos la nueva cabeza de la lista ya invertida



