# DomiRuta — Guía de Funcionamiento del Proyecto

DomiRuta es un sistema en **Python** (sin librerías externas) diseñado para gestionar registros, pedidos, clientes y operaciones usando estructuras de datos construidas desde cero.

---

## ¿Cómo funciona el proyecto en general?

El proyecto se organiza en capas para que cada parte tenga una función clara:

1. **`estructuras/`**: contiene las estructuras de datos básicas y avanzadas (listas, colas, pilas, tabla hash y árbol binario de búsqueda).
2. **`util/`**: contiene funciones recursivas para recorrer y procesar listas sin usar ciclos tradicionales.
3. **`modelo/`**: representa los datos del dominio del proyecto (como clientes, pedidos y operaciones).
4. **`servicios/`**: une las estructuras para administrar clientes (acceso rápido, eliminación sincronizada, listados ordenados y búsquedas por rango), registrar elementos, atender prioridades y llevar control de las acciones realizadas.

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
* **¿Qué es?** Un **Árbol Binario de Búsqueda** genérico donde los datos se organizan en forma de árbol para buscar, consultar por rango y recorrer fácilmente usando estructuras propias (`ListaEnlazada` y `cola`).
* **¿Cómo funciona?** Cada nodo tiene como máximo dos hijos: a la **izquierda** van las claves menores y a la **derecha** las claves mayores.
* **Funciones principales:**
  * `insertar(clave, valor)`: inserta el par en su rama izquierda o derecha según su clave, o actualiza el valor si la clave ya existe.
  * `buscar(clave)`: baja por la izquierda o derecha comparando claves hasta encontrar el valor, o retorna `None` si no está.
  * `eliminar(clave)`: elimina un nodo por clave resolviendo tres casos (hoja/sin hijos, un solo hijo y dos hijos mediante el sucesor inorden).
  * `minimo()` y `maximo()`: retornan el valor asociado a la clave menor o mayor del árbol, o `None` si está vacío.
  * `altura()`, `contar_nodos()` y `contar_hojas()`: calculan recursivamente la altura del árbol, el total de nodos y la cantidad de hojas.
  * `recorrido_inorden()`: devuelve los pares clave-valor ordenados de menor a mayor en una `ListaEnlazada` de `_ParClaveValor`.
  * `recorrido_preorden()`, `recorrido_postorden()` y `recorrido_por_niveles()`: devuelven los valores en `ListaEnlazada` recorriendo raíz-izquierda-derecha, izquierda-derecha-raíz o por anchura usando `cola`.
  * `buscar_rango(minimo, maximo)`: devuelve en una `ListaEnlazada` los pares cuya clave esté dentro de `[minimo, maximo]`, podando ramas innecesarias
  * `esta_vacia()` y `__len__()`: revisan si está vacío y cuántos nodos tiene.

### 9. `DirectorioClientes` (`servicios/directorio_clientes.py`)
* **¿Qué es?** Un servicio genérico que combina `tablahash` y `ArbolBST` para administrar clientes con acceso rápido por clave y consultas ordenadas usando `ListaEnlazada` sin colecciones nativas (`list` ni `tuple`).
* **¿Cómo funciona?** Mantiene sincronizados los registros en `tablahash` (búsquedas y eliminaciones directas por clave) y en `ArbolBST` (recorridos ordenados y búsquedas por rango).
* **Funciones principales:**
  * `registrar_cliente(clave, cliente)`: inserta o actualiza el cliente tanto en `tablahash` como en `ArbolBST`.
  * `buscar_cliente(clave)`: retorna el cliente asociado a la clave, o `None` si no existe.
  * `eliminar_cliente(clave)`: elimina el cliente de ambas estructuras si existe y retorna `True`; si no está, retorna `False`
  * `listar_ordenado()`: devuelve los clientes ordenados según su clave en una `ListaEnlazada`.
  * `buscar_por_rango(minimo, maximo)`: devuelve en una `ListaEnlazada` los clientes cuya clave esté dentro de `[minimo, maximo]`.
  * `esta_vacia()` y `__len__()`: indican si el directorio no tiene clientes y cuántos hay registrados.

### 10. `GestorDomiRuta` (`servicios/gestor_domiruta.py`)
* **¿Qué es?** La clase coordinadora del servicio que conecta varias estructuras para operar en conjunto.
* **¿Cómo funciona?** Usa `TablaHash` para guardar/buscar por código, `ColaPrioridad` para decidir qué se atiende primero y `Pila` para anotar las acciones realizadas.
* **Funciones principales:**
  * `registrar_elemento(codigo, elemento, urgente=False, encolar_pendiente=True)`: registra el elemento, opcionalmente lo pone en la cola de prioridad y anota la acción en el historial.
  * `buscar_por_codigo(codigo)`: busca un elemento registrado por su código.
  * `atender_siguiente()`: saca el siguiente elemento según prioridad y registra la atención en la pila.
  * `ultima_operacion()`: consulta la última acción guardada en el historial sin borrarla.