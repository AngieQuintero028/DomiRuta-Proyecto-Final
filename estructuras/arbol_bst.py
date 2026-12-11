from estructuras.cola import cola
from estructuras.lista_enlazada import ListaEnlazada
from typing import Generic, Optional, TypeVar  # Tipos para claridad y flexibilidad

K = TypeVar("K")  # Tipo genérico para la clave de ordenamiento (por ejemplo, int o str)
V = TypeVar("V")  # Tipo genérico para el valor asociado a la clave


class _NodoBST(Generic[K, V]):  # Clase auxiliar privada para cada nodo del árbol binario de búsqueda
    """Nodo interno de un BST con clave, valor e hijos izquierdo y derecho."""

    def __init__(self, clave: K, valor: V) -> None:  # Constructor del nodo del árbol
        self.clave: K = clave
        self.valor: V = valor  
        self.izquierdo: Optional["_NodoBST[K, V]"] = None  # Subárbol con claves menores
        self.derecho: Optional["_NodoBST[K, V]"] = None  # Subárbol con claves mayores

class _ParClaveValor(Generic[K, V]):
    """Representa un par (clave, valor) sin usar tuplas nativas."""

    def __init__(self, clave: K, valor: V) -> None:
        self.clave: K = clave
        self.valor: V = valor


class ArbolBST(Generic[K, V]):  # Árbol Binario de Búsqueda genérico
    """
    Árbol Binario de Búsqueda (BST) para almacenar y consultar elementos ordenados por clave
    
    """

    def __init__(self) -> None:
        self._raiz: Optional[_NodoBST[K, V]] = None  # Raíz del árbol; empieza vacía (None)
        self._tamano: int = 0  # Contador de nodos insertados

    def esta_vacio(self) -> bool:  # Indica si el árbol no tiene nodos
        return self._raiz is None  

    def __len__(self) -> int:  # Permite usar len(arbol) para saber cuántos elementos hay
        return self._tamano

    def insertar(self, clave: K, valor: V) -> None:  # Inserta un par (clave, valor) o actualiza si la clave ya existe
        def _insertar_rec(nodo: Optional[_NodoBST[K, V]], c: K, v: V) -> _NodoBST[K, V]:  # Función recursiva interna
            if nodo is None:  # Caso base: encontramos el hueco vacío donde va el nuevo nodo
                self._tamano += 1  # Aumentamos el tamaño del árbol al crear un nodo nuevo
                return _NodoBST(c, v)  # Creamos y devolvemos el nuevo nodo
            if c < nodo.clave:  # Si la clave es menor que la del nodo actual
                nodo.izquierdo = _insertar_rec(nodo.izquierdo, c, v)  # Bajamos por la rama izquierda
            elif c > nodo.clave:  # Si la clave es mayor que la del nodo actual
                nodo.derecho = _insertar_rec(nodo.derecho, c, v)  # Bajamos por la rama derecha
            else:  # Si c == nodo.clave, la clave ya existe en el árbol
                nodo.valor = v  # Actualizamos el valor sin duplicar nodos ni alterar _tamano
            return nodo  # Devolvemos el nodo actual para mantener los enlaces intactos

        self._raiz = _insertar_rec(self._raiz, clave, valor)  # Actualizamos la raíz (útil si el árbol estaba vacío)

    def buscar(self, clave: K) -> Optional[V]:  # Busca una clave en el árbol y retorna su valor, o None si no está
        def _buscar_rec(nodo: Optional[_NodoBST[K, V]], c: K) -> Optional[V]:  # Búsqueda recursiva por ramas
            if nodo is None:  # Caso base: llegamos a una rama vacía y no encontramos la clave
                return None  # Retornamos None indicando que no existe
            if c == nodo.clave:  # Si la clave coincide con la del nodo actual
                return nodo.valor  # Devolvemos el valor guardado en este nodo
            if c < nodo.clave:  # Si la clave buscada es menor
                return _buscar_rec(nodo.izquierdo, c)  # Seguimos buscando solo en el subárbol izquierdo
            return _buscar_rec(nodo.derecho, c)  # Si es mayor, buscamos solo en el subárbol derecho

        return _buscar_rec(self._raiz, clave)  # Iniciamos la búsqueda desde la raíz

    def recorrido_inorden(self) -> ListaEnlazada[_ParClaveValor[K, V]]:
        """Devuelve los pares clave-valor ordenados de menor a mayor en una ListaEnlazada."""
        # Recorre izquierda -> raíz -> derecha manteniendo el orden ascendente de claves
        resultado: ListaEnlazada[_ParClaveValor[K, V]] = ListaEnlazada()
 
        def _inorden_rec(nodo: Optional[_NodoBST[K, V]]) -> None:  # Recorrido izquierda -> raíz -> derecha
            if nodo is None:  # Caso base: rama vacía
                return  # Terminamos esta llamada recursiva
            _inorden_rec(nodo.izquierdo)  # 1. Visitamos primero todo el subárbol izquierdo (menores)
            resultado.insertar_final(_ParClaveValor(nodo.clave, nodo.valor))
            _inorden_rec(nodo.derecho)  # 3. Visitamos luego todo el subárbol derecho (mayores)

        _inorden_rec(self._raiz)  # Empezamos el recorrido desde la raíz
        return resultado  # Devolvemos la lista ordenada

    def buscar_rango(self, minimo: K, maximo: K) -> ListaEnlazada[_ParClaveValor[K, V]]:
        """Obtiene los pares cuya clave esté en [minimo, maximo] con poda recursiva."""
        if minimo > maximo:  # Validamos que el rango tenga sentido
            raise ValueError("El límite mínimo no puede ser mayor que el límite máximo.")  # Lanzamos error si está invertido
       
        encontrados: ListaEnlazada[_ParClaveValor[K, V]] = ListaEnlazada()  # Lista con los elementos que caen dentro del rango

        def _rango_rec(nodo: Optional[_NodoBST[K, V]]) -> None:  # Recorrido ordenado con poda por rango
            if nodo is None:  # Caso base: rama vacía
                return  # Salimos de la recursión
            if nodo.clave > minimo:  # Solo vale la pena ir a la izquierda si aún puede haber claves >= minimo
                _rango_rec(nodo.izquierdo)  # Exploramos subárbol izquierdo
            if minimo <= nodo.clave <= maximo:  # Verificamos si la clave actual está dentro del rango
                encontrados.insertar_final(_ParClaveValor(nodo.clave, nodo.valor))  # Guardamos el par clave-valor
            if nodo.clave < maximo:  # Solo vale la pena ir a la derecha si aún puede haber claves <= maximo
                _rango_rec(nodo.derecho)  # Exploramos subárbol derecho

        _rango_rec(self._raiz)  # Iniciamos desde la raíz
        return encontrados  # Devolvemos todos los elementos encontrados en orden

    def minimo(self) -> Optional[V]:
        """Retorna el valor asociado a la clave menor del árbol, o None si está vacío."""
        # Empezamos desde la raíz; si no hay raíz, el árbol está vacío
        
        actual = self._raiz
        if actual is None:
            return None

        # Bajamos siempre a la izquierda porque ahí están las claves menores
        while actual.izquierdo is not None:
            actual = actual.izquierdo

        return actual.valor

    def maximo(self) -> Optional[V]:
        """Retorna el valor asociado a la clave mayor del árbol, o None si está vacío."""
        # Empezamos desde la raíz; si no hay raíz, el árbol está vacío
        actual = self._raiz
        if actual is None:
            return None

        # Bajamos siempre a la derecha porque ahí están las claves mayores
        while actual.derecho is not None:
            actual = actual.derecho

        return actual.valor

    def altura(self) -> int:
        """Retorna la altura del árbol de forma recursiva."""
        # Recursión lineal: calcula la altura de ambos subárboles y toma el mayor + 1
        def _altura_rec(nodo: Optional[_NodoBST[K, V]]) -> int:
            # Caso base: un subárbol vacío no aporta niveles
            if nodo is None:
                return 0
            # Caso recursivo: 1 por el nivel actual más la rama más profunda
            izq = _altura_rec(nodo.izquierdo)
            der = _altura_rec(nodo.derecho)
            return 1 + (izq if izq > der else der)

        return _altura_rec(self._raiz)

    def contar_nodos(self) -> int:
        """Retorna la cantidad total de nodos del árbol de forma recursiva."""
        # Recursión lineal: suma el nodo actual más los subárboles izquierdo y derecho
        def _contar_rec(nodo: Optional[_NodoBST[K, V]]) -> int:
            # Caso base: rama vacía no tiene nodos
            if nodo is None:
                return 0
            # Caso recursivo: cuenta este nodo (1) más los que haya a cada lado
            return 1 + _contar_rec(nodo.izquierdo) + _contar_rec(nodo.derecho)

        return _contar_rec(self._raiz)

    def contar_hojas(self) -> int:
        """Retorna la cantidad de nodos hoja (sin hijos) de forma recursiva."""
        # Recursión lineal: revisa cada rama hasta encontrar nodos terminales
        def _hojas_rec(nodo: Optional[_NodoBST[K, V]]) -> int:
            # Caso base 1: rama vacía
            if nodo is None:
                return 0
            # Caso base 2: no tiene hijo izquierdo ni derecho, entonces es hoja
            if nodo.izquierdo is None and nodo.derecho is None:
                return 1
            # Caso recursivo: suma las hojas encontradas en ambos lados
            return _hojas_rec(nodo.izquierdo) + _hojas_rec(nodo.derecho)

        return _hojas_rec(self._raiz)

    def recorrido_preorden(self) -> ListaEnlazada[V]:
        """Recorre el árbol en orden: raíz -> izquierda -> derecha."""
        resultado: ListaEnlazada[V] = ListaEnlazada()

        def _preorden_rec(nodo: Optional[_NodoBST[K, V]]) -> None:
            # Caso base: rama vacía
            if nodo is None:
                return
            # Caso recursivo: primero el nodo actual, luego izquierda y derecha
            resultado.insertar_final(nodo.valor)
            _preorden_rec(nodo.izquierdo)
            _preorden_rec(nodo.derecho)

        _preorden_rec(self._raiz)
        return resultado

    def recorrido_postorden(self) -> ListaEnlazada[V]:
        """Recorre el árbol en orden: izquierda -> derecha -> raíz."""
        resultado: ListaEnlazada[V] = ListaEnlazada()

        def _postorden_rec(nodo: Optional[_NodoBST[K, V]]) -> None:
            # Caso base: rama vacía
            if nodo is None:
                return
            # Caso recursivo: primero izquierda y derecha, al final el nodo actual
            _postorden_rec(nodo.izquierdo)
            _postorden_rec(nodo.derecho)
            resultado.insertar_final(nodo.valor)

        _postorden_rec(self._raiz)
        return resultado

    def recorrido_por_niveles(self) -> ListaEnlazada[V]:
        """Recorre el árbol nivel por nivel (anchura) usando la Cola propia."""
        resultado: ListaEnlazada[V] = ListaEnlazada()
        if self._raiz is None:
            return resultado

        cola_nodos: cola[_NodoBST[K, V]] = cola()
        cola_nodos.encolar(self._raiz)

        while not cola_nodos.esta_vacia():
            actual = cola_nodos.desencolar()
            resultado.insertar_final(actual.valor)
            if actual.izquierdo is not None:
                cola_nodos.encolar(actual.izquierdo)
            if actual.derecho is not None:
                cola_nodos.encolar(actual.derecho)

        return resultado

    def eliminar(self, clave: K) -> bool:
        """Elimina un nodo por clave cubriendo: sin hijos, un hijo y dos hijos."""
        eliminado = False

        def _minimo_nodo(nodo: _NodoBST[K, V]) -> _NodoBST[K, V]:
            # Baja por la izquierda hasta el nodo con menor clave de la rama
            actual = nodo
            while actual.izquierdo is not None:
                actual = actual.izquierdo
            return actual

        def _eliminar_rec(nodo: Optional[_NodoBST[K, V]], c: K) -> Optional[_NodoBST[K, V]]:
            nonlocal eliminado
            # Caso base: no se encontró la clave en esta rama
            if nodo is None:
                return None

            if c < nodo.clave:
                nodo.izquierdo = _eliminar_rec(nodo.izquierdo, c)
            elif c > nodo.clave:
                nodo.derecho = _eliminar_rec(nodo.derecho, c)
            else:
                eliminado = True
                # Caso 1: nodo sin hijos (hoja)
                if nodo.izquierdo is None and nodo.derecho is None:
                    return None
                # Caso 2: un solo hijo (izquierdo o derecho)
                if nodo.izquierdo is None:
                    return nodo.derecho
                if nodo.derecho is None:
                    return nodo.izquierdo
                # Caso 3: dos hijos -> reemplaza con el sucesor inorden (menor de la derecha)
                sucesor = _minimo_nodo(nodo.derecho)
                nodo.clave = sucesor.clave
                nodo.valor = sucesor.valor
                nodo.derecho = _eliminar_rec(nodo.derecho, sucesor.clave)

            return nodo

        self._raiz = _eliminar_rec(self._raiz, clave)
        if eliminado:
            self._tamano -= 1
        return eliminado