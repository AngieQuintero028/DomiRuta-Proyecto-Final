# DomiRuta — Guía de Funcionamiento del Proyecto

DomiRuta es un sistema en **Python** (sin librerías externas) diseñado para gestionar registros, pedidos, clientes y operaciones usando estructuras de datos construidas desde cero.

---

## ¿Cómo funciona el proyecto en general?

El proyecto se organiza en capas para que cada parte tenga una función clara:

1. **`estructuras/`**: contiene las estructuras de datos básicas y avanzadas (listas, colas, pilas, tabla hash, árbol binario de búsqueda y directorio de clientes).
2. **`util/`**: contiene funciones recursivas para recorrer y procesar listas sin usar ciclos tradicionales.
3. **`modelo/`**: representa los datos del dominio del proyecto (como clientes, pedidos y operaciones).
4. **`servicios/`**: une las estructuras para registrar elementos, atender prioridades y llevar control de las acciones realizadas.

---

## ¿Qué hace y cómo funciona cada clase o estructura?

### 1. `Nodo` (`estructuras/nodo.py`)
* **¿Qué es?** Es la pieza básica de las estructuras enlazadas, como un vagón de un tren.
* **¿Cómo funciona?** Guarda dos cosas: un `dato` (la información que quieres almacenar) y `siguiente` (una referencia al próximo `Nodo`, o `None` si es el último).

### 2. `ListaEnlazada` (`estructuras/lista_enlazada.py`)
* **¿Qué es?** Una colección de `Nodo` conectados uno tras otro desde una `cabeza` (inicio).
* **¿Cómo funciona?** Para leer, insertar o eliminar en una posición, recorre los nodos enlazados siguiendo `siguiente`.
* **Funciones principales:**
  * `esta_vacia()` y `__len__()`: indican si está vacía o cuántos elementos tiene.
  * `insertar_inicio(dato)` e `insertar_final(dato)`: agregan un elemento al principio o al final.
  * `obtener(indice)` y `buscar(dato)`: consultan por posición o verifican si existe un valor.
  * `insertar_en(indice, dato)` y `eliminar(dato)`: insertan en una posición específica o quitan un elemento.
  * `__str__()`: muestra los elementos en formato legible.

### 3. Funciones recursivas (`util/recursion.py`)
* **¿Qué son?** Funciones que se llaman a sí mismas para resolver un problema paso a paso hasta llegar a un **caso base** (cuando ya no hay más elementos por revisar).
* **¿Cómo funcionan?** Cada llamada reduce o avanza en la lista hasta detenerse y devolver el resultado acumulado.
* **Funciones incluidas:**
  * `sumar_valores`: suma valores numéricos de forma recursiva.
  * `contar_urgentes`: cuenta cuántos elementos cumplen la condición de urgentes.
  * `buscar_recursivo`: busca un elemento recorriendo nodo a nodo de forma recursiva.
  * `invertir_lista`: cambia el orden de los elementos para dejar la lista invertida.

### 4. `cola` (`estructuras/cola.py`)
* **¿Qué es?** Una fila donde rige el principio **FIFO** (*el primero en entrar es el primero en salir*), igual que hacer fila para ser atendido.
* **¿Cómo funciona?** Los elementos nuevos entran por el final (`_final`) y salen por el frente (`_frente`).
* **Funciones principales:**
  * `encolar(dato)`: agrega un elemento al final de la fila.
  * `frente()`: muestra quién va primero sin sacarlo.
  * `desencolar()`: saca y devuelve el primer elemento de la fila.
  * `esta_vacia()` y `__len__()`: consultan si hay elementos y cuántos son.

### 5. `ColaPrioridad` (`estructuras/cola_prioridad.py`)
* **¿Qué es?** Una fila inteligente que da preferencia a lo **urgente**, pero respeta el orden de llegada dentro de cada grupo.
* **¿Cómo funciona?** Usa dos colas internas (`_urgentes` y `_normales`). Al sacar un elemento, primero revisa si hay urgentes; solo si no hay urgentes, saca de los normales.
* **Funciones principales:**
  * `encolar(dato, urgente=False)`: envía el elemento a urgentes o a normales.
  * `desencolar()`: saca el siguiente urgente (si hay) o el siguiente normal.
  * `ver_siguiente()`: muestra cuál es el próximo en salir sin quitarlo.
  * `esta_vacia()` y `__len__()`: revisan el estado y el total de elementos.

### 6. `Pila` (`estructuras/pila.py`)
* **¿Qué es?** Una estructura **LIFO** (*el último en entrar es el primero en salir*), como una pila de platos o el botón de "deshacer".
* **¿Cómo funciona?** Todo entra y sale por la parte superior llamada `cima`.
* **Funciones principales:**
  * `apilar(dato)`: coloca un elemento encima de la pila.
  * `cima()`: mira el elemento de arriba sin sacarlo.
  * `desapilar()`: quita y devuelve el último elemento que entró.
  * `esta_vacia()` y `__len__()`: indican si está vacía y su tamaño.

### 7. `TablaHash` (`estructuras/tabla_hash.py`)
* **¿Qué es?** Una estructura pensada para guardar y buscar datos rápidamente usando una `clave` (como un código o ID).
* **¿Cómo funciona?** Convierte la `clave` en un índice usando `_hash` para ubicar una casilla (*bucket*). Si dos claves caen en la misma casilla (colisión), se guardan encadenadas en una `ListaEnlazada`. Si se llena mucho (factor de carga mayor a `0.7`), duplica su capacidad y reubica los datos.
* **Funciones principales:**
  * `insertar(clave, valor)`: guarda un dato nuevo o actualiza el valor si la clave ya existe.
  * `obtener(clave)`: devuelve el valor asociado a esa clave.
  * `eliminar(clave)`: borra la clave y retorna su valor.
  * `contiene(clave)`: devuelve `True` o `False` según si existe la clave.
  * `esta_vacia()` y `__len__()`: muestran el estado y cantidad de registros.

### 8. `ArbolBST` (`estructuras/arbol_bst.py`)
* **¿Qué es?** Un **Árbol Binario de Búsqueda** donde los datos se organizan en forma de árbol para buscar y ordenar fácilmente.
* **¿Cómo funciona?** Cada nodo tiene como máximo dos hijos: a la **izquierda** van las claves menores y a la **derecha** las claves mayores.
* **Funciones principales:**
  * `insertar(clave, valor)`: ubica el dato en su rama izquierda o derecha según su clave.
  * `buscar(clave)`: baja por la izquierda o derecha comparando claves hasta encontrar el dato.
  * `recorrido_inorden()`: recorre izquierda, nodo actual y derecha para entregar todo ordenado de menor a mayor.
  * `buscar_rango(minimo, maximo)`: devuelve los elementos cuya clave esté dentro del rango indicado, evitando revisar ramas que no aplican.
  * `esta_vacia()` y `__len__()`: revisan si está vacío y cuántos nodos tiene.

### 9. `DirectorioClientes` (`estructuras/directorio_clientes.py`)
* **¿Qué es?** Una clase que junta dos estructuras para aprovechar lo mejor de ambas al manejar clientes.
* **¿Cómo funciona?** Guarda los clientes en una `TablaHash` (para encontrarlos rápido por clave) y al mismo tiempo en un `ArbolBST` (para listarlos en orden o buscar por rango).
* **Funciones principales:**
  * `registrar_cliente(clave, cliente)`: guarda o actualiza el cliente en ambas estructuras.
  * `buscar_cliente(clave)`: busca un cliente por su clave.
  * `listar_ordenado()`: devuelve los clientes ordenados según su clave.
  * `buscar_por_rango(minimo, maximo)`: consulta clientes dentro de un rango de claves.
  * `esta_vacia()` y `__len__()`: indican si hay clientes registrados y cuántos son.

### 10. `GestorDomiRuta` (`servicios/gestor_domiruta.py`)
* **¿Qué es?** La clase coordinadora del servicio que conecta varias estructuras para operar en conjunto.
* **¿Cómo funciona?** Usa `TablaHash` para guardar/buscar por código, `ColaPrioridad` para decidir qué se atiende primero y `Pila` para anotar las acciones realizadas.
* **Funciones principales:**
  * `registrar_elemento(codigo, elemento, urgente=False, encolar_pendiente=True)`: registra el elemento, opcionalmente lo pone en la cola de prioridad y anota la acción en el historial.
  * `buscar_por_codigo(codigo)`: busca un elemento registrado por su código.
  * `atender_siguiente()`: saca el siguiente elemento según prioridad y registra la atención en la pila.
  * `ultima_operacion()`: consulta la última acción guardada en el historial sin borrarla.