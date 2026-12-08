from typing import Generic, List, Optional, Tuple, TypeVar
from estructuras.lista_enlazada import ListaEnlazada # Reutilizamos ListaEnlazada para encadenar colisiones

K = TypeVar("K") # Tipo generico para la clave (por ejemplo, str o int)
V = TypeVar("V") # Tipo generico para el valor asociado a la clave

class tablahash(Generic[K, V]): # Tabla Hash generica con resolucion de colisiones por encadenamiento
    """
    Tabla hash con encadenamiento en listas enlazadas y redimensionamiento automatico

    """
    def __init__(self, capacidad_inicial: int = 11): # Constructor con capacidad inicial prima (11)
        if capacidad_inicial <= 0: # Validamos que la capacidad sea positiva
            raise ValueError("La capacidad inicial debe ser mayor que 0")
        self._capacidad: int = capacidad_inicial # Cantidad total de casillas (buckets) disponibles
        self._tamano: int = 0 # Cantidad total de pares (clave, valor) almacenados
        self._buckets: List[ListaEnlazada] = [ #Creamos una lista de casillas
            ListaEnlazada() for _ in range(self._capacidad) # Cada casilla inicia con su propia ListaEnlazada vacia
        ]

    def _hash(self, clave: K) -> int: # Convierte una clave en un indice valido entre 0 y _capacidad - 1
        return hash(clave) % self._capacidad # Usamos hash() de Python y modulo para ajustar al tamano actual

    def esta_vacia(self) -> bool:  # Indica si la tabla no contiene elementos
        return self._tamano == 0  # Verdadero si no hay ningún par guardado

    def __len__(self) -> int:  # Permite usar len(tabla) para conocer cuántos pares hay
        return self._tamano  # Devuelve el número total de elementos guardados

    def _redimensionar(self):
        self._buckets_anteriores = self._buckets # Guardamos los buckets actuales antes de reemplazarlos
        self._capacidad = self._capacidad * 2 # Duplicamos la capacidad de la tabla 
        self._tamano = 0 # Reiniciamos el contador, volvera a sumarse al reinsertar cada par
        self._buckets = [ # Creamos el nuevo arreglo de buckets vacios
            ListaEnlazada() for _ in range(self._capacidad) # Cada nueva casilla inicia con su ListaEnlazada
        ]
        for bucket in self._buckets_anteriores: # Recorremos cada bucket anterior
            actual = bucket.cabeza # Empezamos desde la cabeza de la ListaEnlazada del bucket
            while actual is not None: # Recorremos todos los nodos de esa lista
                clave, valor = actual.dato # Desempaquetamos la tupla (clave, valor)
                self.insertar(clave, valor) # Reinsertamos en la tabla ya con la nueva capacidad
                actual = actual.siguiente # Avanzamos al siguiente nodo

    def _redimensionar(self) -> None:  # Duplica la capacidad y reubica todos los pares existentes
        buckets_anteriores = self._buckets  # Guardamos los buckets actuales antes de reemplazarlos
        self._capacidad = self._capacidad * 2  # Duplicamos la capacidad de la tabla
        self._tamano = 0  # Reiniciamos el contador; volverá a sumarse al reinsertar cada par
        self._buckets = [  # Creamos el nuevo arreglo de buckets vacíos
            ListaEnlazada() for _ in range(self._capacidad)  # Cada nueva casilla inicia con su ListaEnlazada
        ]
        for bucket in buckets_anteriores:  # Recorremos cada bucket anterior
            actual = bucket._cabeza  # Empezamos desde la cabeza de la ListaEnlazada del bucket
            while actual is not None:  # Recorremos todos los nodos de esa lista
                clave, valor = actual.dato  # Desempaquetamos la tupla (clave, valor)
                self.insertar(clave, valor)  # Reinsertamos en la tabla ya con la nueva capacidad
                actual = actual.siguiente  # Avanzamos al siguiente nodo

    def insertar(self, clave: K, valor: V) -> None:  # Inserta un par (clave, valor) o actualiza si la clave ya existe
        indice = self._hash(clave)  # Calculamos el índice del bucket correspondiente
        bucket = self._buckets[indice]  # Obtenemos la ListaEnlazada en ese índice
        actual = bucket._cabeza  # Empezamos a recorrer los elementos encadenados
        while actual is not None:  # Buscamos si la clave ya está guardada
            clave_existente, _ = actual.dato  # Tomamos la clave del nodo actual
            if clave_existente == clave:  # Si encontramos la misma clave
                actual.dato = (clave, valor)  # Actualizamos el valor sin aumentar _tamano
                return  # Terminamos aquí
            actual = actual.siguiente  # Pasamos al siguiente nodo

        if (self._tamano + 1) / self._capacidad > 0.7:  # Verificamos factor de carga antes de insertar nuevo
            self._redimensionar()  # Redimensionamos si se supera el umbral de 0.7
            indice = self._hash(clave)  # Recalculamos el índice con la nueva capacidad
            bucket = self._buckets[indice]  # Obtenemos el bucket actualizado

        bucket.insertar_final((clave, valor))  # Agregamos el nuevo par (clave, valor) al final de la lista
        self._tamano += 1  # Incrementamos la cantidad total de elementos

    def obtener(self, clave: K) -> V:  # Devuelve el valor asociado a una clave
        indice = self._hash(clave)  # Calculamos el índice del bucket
        bucket = self._buckets[indice]  # Obtenemos la ListaEnlazada de ese bucket
        actual = bucket._cabeza  # Empezamos en el primer nodo
        while actual is not None:  # Recorremos la lista del bucket
            clave_existente, valor_existente = actual.dato  # Desempaquetamos (clave, valor)
            if clave_existente == clave:  # Si coincide la clave buscada
                return valor_existente  # Devolvemos su valor asociado
            actual = actual.siguiente  # Avanzamos al siguiente nodo
        raise KeyError(f"Clave no encontrada en la tabla hash: {clave!r}")  # Error si no se encontró

    def eliminar(self, clave: K) -> V:  # Elimina una clave de la tabla y retorna su valor
        indice = self._hash(clave)  # Calculamos el índice del bucket
        bucket = self._buckets[indice]  # Obtenemos la ListaEnlazada del bucket
        actual = bucket._cabeza  # Empezamos en la cabeza
        anterior = None  # Guardará el nodo anterior para poder desenlazar
        while actual is not None:  # Recorremos los nodos del bucket
            clave_existente, valor_existente = actual.dato  # Obtenemos clave y valor
            if clave_existente == clave:  # Si encontramos la clave a eliminar
                if anterior is None:  # Si el nodo estaba al inicio de la lista
                    bucket._cabeza = actual.siguiente  # La nueva cabeza es el siguiente nodo
                else:  # Si estaba en medio o al final
                    anterior.siguiente = actual.siguiente  # Saltamos el nodo actual en el enlace
                self._tamano -= 1  # Reducimos en 1 el tamaño de la tabla
                return valor_existente  # Devolvemos el valor que tenía la clave
            anterior = actual  # Actualizamos anterior antes de avanzar
            actual = actual.siguiente  # Pasamos al siguiente nodo
        raise KeyError(f"No se puede eliminar; clave no encontrada: {clave!r}")  # Error si no existe

    def contiene(self, clave: K) -> bool:  # Indica si una clave existe actualmente en la tabla
        try:  # Intentamos buscar la clave usando obtener
            self.obtener(clave)  # Si existe, no lanza error
            return True  # Retornamos True
        except KeyError:  # Si lanza KeyError, la clave no está en la tabla
            return False  # Retornamos False

