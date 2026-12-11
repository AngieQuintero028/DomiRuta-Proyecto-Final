from typing import Generic, Optional, TypeVar
from estructuras.arbol_bst import _ParClaveValor
from estructuras.lista_enlazada import ListaEnlazada 
K = TypeVar("K")
V = TypeVar("V")

class tablahash(Generic[K, V]):
    """
    Tabla hash con encadenamiento en listas enlazadas y redimensionamiento automatico

    """
    def __init__(self, capacidad_inicial: int = 11): # Constructor con capacidad inicial prima (11)
        if capacidad_inicial <= 0:
            raise ValueError("La capacidad inicial debe ser mayor que 0")
        self._capacidad: int = capacidad_inicial # Cantidad total de casillas (buckets) disponibles
        self._tamano: int = 0 # Cantidad total de pares (clave, valor) almacenados
        self._buckets: ListaEnlazada[ListaEnlazada[_ParClaveValor[K, V]]] = ListaEnlazada()
        for _ in range(self._capacidad): # Cada casilla inicia con su propia ListaEnlazada vacia
            self._buckets.insertar_final(ListaEnlazada())

    def _crear_buckets(self, capacidad: int) -> ListaEnlazada[ListaEnlazada[_ParClaveValor[K, V]]]:
        buckets: ListaEnlazada[ListaEnlazada[_ParClaveValor[K, V]]] = ListaEnlazada()
        for _ in range(capacidad):
            buckets.insertar_final(ListaEnlazada())
        return buckets

    def _obtener_bucket(self, indice: int) -> ListaEnlazada[_ParClaveValor[K, V]]:
        actual = self._buckets.cabeza
        pos = 0
        while actual is not None:
            if pos == indice:
                return actual.dato
            actual = actual.siguiente
            pos += 1
        raise IndexError("Índice de bucket fuera de rango")

    def _hash(self, clave: K) -> int: # Convierte una clave en un indice valido entre 0 y _capacidad - 1
        return hash(clave) % self._capacidad # Usamos hash() de Python y modulo para ajustar al tamano actual

    def esta_vacia(self) -> bool:  # Indica si la tabla no contiene elementos
        return self._tamano == 0  # Verdadero si no hay ningún par guardado

    def __len__(self) -> int:  # Permite usar len(tabla) para conocer cuántos pares hay
        return self._tamano  # Devuelve el número total de elementos guardados

    def _redimensionar(self) -> None:
        buckets_anteriores = self._buckets # Guardamos los buckets actuales antes de reemplazarlos
        self._capacidad = self._capacidad * 2 # Duplicamos la capacidad de la tabla 
        self._tamano = 0 # Reiniciamos el contador, volvera a sumarse al reinsertar cada par
        self._buckets = self._crear_buckets(self._capacidad)
        
        bucket_actual = buckets_anteriores.cabeza
        while bucket_actual is not None:
            nodo_par = bucket_actual.dato.cabeza
            while nodo_par is not None:
                par: _ParClaveValor[K, V] = nodo_par.dato
                self.insertar(par.clave, par.valor)
                nodo_par = nodo_par.siguiente
            bucket_actual = bucket_actual.siguiente

    def insertar(self, clave: K, valor: V) -> None:  # Inserta un par (clave, valor) o actualiza si la clave ya existe
        indice = self._hash(clave)  # Calculamos el índice del bucket correspondiente
        bucket = self._obtener_bucket(indice)  # Obtenemos la ListaEnlazada en ese índice
        actual = bucket.cabeza  # Empezamos a recorrer los elementos encadenados
        while actual is not None:  # Buscamos si la clave ya está guardada
            par_existente: _ParClaveValor[K, V] = actual.dato  # Tomamos el par del nodo actual
            if par_existente.clave == clave:  # Si encontramos la misma clave
                par_existente.valor = valor  # Actualizamos el valor sin aumentar _tamano
                return  # Terminamos aquí
            actual = actual.siguiente  # Pasamos al siguiente nodo

        if (self._tamano + 1) / self._capacidad > 0.7:  # Verificamos factor de carga antes de insertar nuevo
            self._redimensionar()  # Redimensionamos si se supera el umbral de 0.7
            indice = self._hash(clave)  # Recalculamos el índice con la nueva capacidad
            bucket = self._obtener_bucket(indice)  # Obtenemos el bucket actualizado

        bucket.insertar_final(_ParClaveValor(clave, valor))  # Agregamos el nuevo par (clave, valor) al final de la lista
        self._tamano += 1  # Incrementamos la cantidad total de elementos

    def obtener(self, clave: K) -> V:  # Devuelve el valor asociado a una clave
        indice = self._hash(clave)  # Calculamos el índice del bucket
        bucket = self._obtener_bucket(indice)  # Obtenemos la ListaEnlazada de ese bucket
        actual = bucket.cabeza  # Empezamos en el primer nodo
        while actual is not None:  # Recorremos la lista del bucket
            par: _ParClaveValor[K, V] = actual.dato  # Tomamos el par del nodo actual
            if par.clave == clave:  # Si coincide la clave buscada
                return par.valor  # Devolvemos su valor asociado
            actual = actual.siguiente  # Avanzamos al siguiente nodo
        raise KeyError(f"Clave no encontrada en la tabla hash: {clave!r}")  # Error si no se encontró

    def eliminar(self, clave: K) -> V:  # Elimina una clave de la tabla y retorna su valor
        indice = self._hash(clave)  # Calculamos el índice del bucket
        bucket = self._obtener_bucket(indice)  # Obtenemos la ListaEnlazada del bucket
        actual = bucket.cabeza  # Empezamos en la cabeza
        anterior = None  # Guardará el nodo anterior para poder desenlazar
        while actual is not None:  # Recorremos los nodos del bucket
            par: _ParClaveValor[K, V] = actual.dato  # Obtenemos el par (clave, valor)
            if par.clave == clave:  # Si encontramos la clave a eliminar
                if anterior is None:  # Si el nodo estaba al inicio de la lista
                    bucket.cabeza = actual.siguiente  # La nueva cabeza es el siguiente nodo
                else:  # Si estaba en medio o al final
                    anterior.siguiente = actual.siguiente  # Saltamos el nodo actual en el enlace
                self._tamano -= 1  # Reducimos en 1 el tamaño de la tabla
                return par.valor  # Devolvemos el valor que tenía la clave
            anterior = actual  # Actualizamos anterior antes de avanzar
            actual = actual.siguiente  # Pasamos al siguiente nodo
        raise KeyError(f"No se puede eliminar; clave no encontrada: {clave!r}")  # Error si no existe

    def contiene(self, clave: K) -> bool:  # Indica si una clave existe actualmente en la tabla
        try:  # Intentamos buscar la clave usando obtener
            self.obtener(clave)  # Si existe, no lanza error
            return True  # Retornamos True
        except KeyError:  # Si lanza KeyError, la clave no está en la tabla
            return False  # Retornamos False

