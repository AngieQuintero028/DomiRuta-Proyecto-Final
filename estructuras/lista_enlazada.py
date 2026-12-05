from typing import Generic, Optional, TypeVar
from estructuras.nodo import nodo

T = TypeVar("T")

class ListaEnlazada(Generic[T]):
    def __init__(self):
        self.cabeza: Optional[nodo[T]] = None  #Apunta al primer nodo de la lista (empieza vacia)
        self._cola: Optional[nodo[T]] = None
        self.tamano = 0     #Cuenta cuantos elementos hay


    def esta_vacia(self) -> bool:
        # O(1): Retorna True si la cabeza es None (no hay elementos)
        return self.cabeza is None

    """
    este bloque len permite usar la funcion len(tu lista) para ver cuantos elementos tiene 
    de forma instantanea
    """
    
    def __len__(self) -> int:
        # O(1): Devuelve el numero total de elementos almacenados
        return self.tamano

    def insertar_inicio(self, dato: T) -> None:
        # O(1): Agrega un nuevo elemento al inicio
        nuevo_nodo = nodo(dato) # Creamos un nuevo vagon o nodo que guarda el dato que pasaste por parametro
        nuevo_nodo.siguiente = self.cabeza #El puntero del nuevo nodo ahora apunta a donde antes apuntaba la cabeza. asi no perdemos la lista que ya teniamos
        self.cabeza = nuevo_nodo # Convertimos el nuevo nodo ahora en la nueva cabeza
        
        # Si estaba vacía, el nuevo nodo también es la cola.
        if self._cola is None:
            self._cola = nuevo_nodo
        self.tamano += 1 # Sumamos uno al contador de tamano de la lista

    def insertar_final(self, dato: T) -> None:
        # O(1): Agrega un nuevo elemento al final usando el puntero _cola
        nuevo_nodo = nodo(dato)
        if self.esta_vacia(): # Si la lista esta vacia, el nuevo nodo es tanto el primero como el ultimo
            self.cabeza = nuevo_nodo 
            self._cola = nuevo_nodo
        else:
            # En una lista no vacía, la cola debe existir.
            assert self._cola is not None
            self._cola.siguiente = nuevo_nodo # Si ya habia elementos, el nodo que era el ultimo ahora apunta al nuevo nodo
            self._cola = nuevo_nodo # Actualizamos la referencia cola para que el nuevo nodo sea ahora el ultimo de la fila
        self.tamano += 1 # Incrementamos el tamano total

    def obtener(self, pos:int) -> T:
        # O(n): Retorna el dato en la posicion indicada o lanza IndexError si no es valida
        if pos <0 or pos >= self.tamano: #Validamos que la posicion pedida no sea negativa ni mayor o igual al tamano total de la lista
            raise IndexError("La posicion esta fuera de rango en la lista enlazada")

        actual = self.cabeza
        for _ in range(pos): # Damos tantos pasos hacia adelante como indique la posicion para llegar al nodo exacto
            actual = actual.siguiente #Type: ignore
        assert actual is not None
        return actual.dato # type: ignore Devolvemos el valor que esta guardado en ese nodo

    def buscar(self, dato: T) -> int:
        # O(n): Retorna la posicion de la primera coincidencia del dato o -1 si no existe
        actual = self.cabeza #Arrancamos desde el inicio con el contador de posiciones en 0
        pos = 0

        while actual is not None: #Recorremos nodo por nodo mientras existan elementos
            if actual.dato == dato: # Si el dato del nodo actual coincide con lo que buscamos, devolvemos de inmediato la posicion
                return pos
            actual = actual.siguiente # Si no es, avanzamos al siguiente nodo y sumamos uno a la posicion
            pos += 1
        return -1 # Si el ciclo termina y no encontramos nada, devolvemos -1

    def insertar_en(self, pos: int, dato: T) -> None: # Define el self (la lista actual), pos (la posicion entera donde quieres meter el dato) y dato(el valor que vas a guardar)
        # O(n): Insertar un dato en la posicion indicada validando que exista.
        if pos < 0 or pos > self.tamano: #Si la posicion es menor que 0 o mayor que el tamano actual de la lista. si es asi, no se puede insertar ahi
            raise IndexError("Posicion fuera de rango para insertar") #detiene el metodo y lanza error

        if pos == 0:
            self.insertar_inicio(dato)
            return
        
        if pos == self.tamano: # Si la posicion es igual al tamano actual (ej, la lista tiene 3 elementos y quieres ponerlo en la posicion 3), significa quie va al final
            self.insertar_final(dato)
            return

        actual = self.cabeza # Si va en el medio, empieza a caminar desde el primer nodo de la lista
        for _ in range (pos -1): #Repite el avance post - 1 veces porque para insertar en una posicion, necesito pararme en el nodo anterior a ese lugar para poder abrir espacio y enganchar el nuevo nodo
            actual = actual.siguiente #En cada vuelta del ciclo, mueve actual al siguiente nodo

        nuevo_nodo = nodo(dato)
        nuevo_nodo.siguiente = actual.siguiente
        actual.siguiente = nuevo_nodo
        self.tamano += 1

    def eliminar(self, dato: T)->bool:
        # 0(n): Elimina la primera coincidencia del dato y retorna True o False
        actual = self.cabeza # Empezamos revisando desde el primer nodo de la lista
        anterior = None # Al principio no hay nodo anterior al primero

        while actual is not None: # Recorremos la lista mientras queden nodos por mirar
          if actual.dato == dato: # Preguntamos si este nodo tiene el dato que queremos borrar
            if anterior is None: # Si anterior es None, el nodo a borrar es el primero (la cabeza)
                self.cabeza = actual.siguiente # La nueva cabeza pasa a ser el siguiente nodo
                if self.cabeza is None: # Si la lista quedo totalmente vacia
                  self._cola = None # Tambien dejamos la cola apuntando a None
            else: # Si el nodo a borrar esta en el medio o al final
                anterior.siguiente = actual.siguiente # Saltamos el nodo actual conectando el anterior con el siguiente
                if actual.siguiente is None: # Si el nodo que borramos era el ultimo de la lista
                    self._cola = anterior # El nodo anterior pasa a ser la nueva cola

            self.tamano -= 1 # Restamos 1 al contador de tamano de la lista
            return True # Devolvemos True porque si encontramos y borramos el dato

          anterior = actual
          actual = actual.siguiente

        return False # Si terminamos de revisar todo y no estaba, devolvemos false

    def __str__(self):
        # O(n): Convierte la lista en un texto legible para usar con print ()
        if self.cabeza is None: #Si la lista nbo tiene elementos
            return "[]" # Devolvemos unos corchetes vacios

        resultado = "" # Usamos un texto vacío en lugar de una lista para cumplir la regla del proyecto
        actual = self.cabeza # Empezamos a recorrer desde el primer nodo

        while actual is not None: # Recorremos mientras haya nodos por visitar
            if resultado != "": # Si ya agregamos al menos un dato antes, ponemos la flecha separadora
                resultado += " -> "
            resultado += str(actual.dato) # Convertimos el dato a texto y lo pegamos al final
            actual = actual.siguiente # Avanzamos al siguiente nodo

        return resultado # Devolvemos toda la cadena armada