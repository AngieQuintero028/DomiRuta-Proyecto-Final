from estructuras.arbol_bst import ArbolBST
from estructuras.cola import cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.nodo import nodo
from estructuras.pila import pila
from estructuras.tabla_hash import tablahash
from modelo.pedido import EstadoPedido, Pedido
from servicios.gestor_domiruta import GestorDomiRuta
from servicios.directorio_clientes import DirectorioClientes
from util.recursion import invertir_lista


def prueba_lista_enlazada() -> None:
    lista: ListaEnlazada[int] = ListaEnlazada()
    assert lista.esta_vacia() is True
    assert len(lista) == 0

    lista.insertar_final(10)
    lista.insertar_inicio(5)
    lista.insertar_final(20)
    assert len(lista) == 3
    assert lista.obtener(0) == 5
    assert lista.obtener(1) == 10
    assert lista.obtener(2) == 20
    assert lista.buscar(10) == 1
    assert lista.buscar(99) == -1

    lista.eliminar(10)
    assert len(lista) == 2
    assert lista.buscar(10) == -1

def prueba_cola_prioridad() -> None:
    fila: cola[str] = cola()
    fila.encolar("Primero")
    fila.encolar("Segundo")
    assert fila.frente() == "Primero"
    assert fila.desencolar() == "Primero"
    assert fila.desencolar() == "Segundo"
    assert fila.esta_vacia() is True

    prioridad: ColaPrioridad[str] = ColaPrioridad()
    prioridad.encolar("Normal 1", urgente=False)
    prioridad.encolar("Urgente 1", urgente=True)
    prioridad.encolar("Normal 2", urgente=False)
    prioridad.encolar("Urgente 2", urgente=True)

    assert prioridad.desencolar() == "Urgente 1"
    assert prioridad.desencolar() == "Urgente 2"
    assert prioridad.desencolar() == "Normal 1"
    assert prioridad.desencolar() == "Normal 2"
    assert prioridad.esta_vacia() is True

def prueba_pila_hash_bst_y_directorio() -> None:
    pila_prueba: pila[str] = pila()
    pila_prueba.apilar("Acción 1")
    pila_prueba.apilar("Acción 2")
    assert pila_prueba.cima() == "Acción 2"
    assert pila_prueba.desapilar() == "Acción 2"
    assert pila_prueba.desapilar() == "Acción 1"

    tabla: tablahash[str, int] = tablahash()
    tabla.insertar("C1", 100)
    tabla.insertar("C2", 200)
    assert tabla.contiene("C1") is True
    assert tabla.obtener("C2") == 200
    tabla.eliminar("C1")
    assert tabla.contiene("C1") is False

    arbol: ArbolBST[int, str] = ArbolBST()
    arbol.insertar(20, "Veinte")
    arbol.insertar(10, "Diez")
    arbol.insertar(30, "Treinta")
    assert arbol.buscar(10) == "Diez"
    recorrido = arbol.recorrido_inorden()
    nodo_1 = recorrido.cabeza
    nodo_2 = nodo_1.siguiente if nodo_1 is not None else None
    nodo_3 = nodo_2.siguiente if nodo_2 is not None else None
    assert nodo_1 is not None and nodo_1.dato.clave == 10
    assert nodo_2 is not None and nodo_2.dato.clave == 20
    assert nodo_3 is not None and nodo_3.dato.clave == 30
    assert nodo_3.siguiente is None

    rango = arbol.buscar_rango(10, 25)
    r_1 = rango.cabeza
    r_2 = r_1.siguiente if r_1 is not None else None
    assert r_1 is not None and r_1.dato.clave == 10
    assert r_2 is not None and r_2.dato.clave == 20
    assert r_2.siguiente is None

    directorio: DirectorioClientes[str, str] = DirectorioClientes()
    directorio.registrar_cliente("002", "Ana")
    directorio.registrar_cliente("001", "Luis")
    assert directorio.buscar_cliente("001") == "Luis"
    clientes = directorio.listar_ordenado()
    c_1 = clientes.cabeza
    c_2 = c_1.siguiente if c_1 is not None else None
    assert c_1 is not None and c_1.dato == "Luis"
    assert c_2 is not None and c_2.dato == "Ana"
    assert c_2.siguiente is None

def prueba_gestor() -> None:
    gestor: GestorDomiRuta[str] = GestorDomiRuta()
    gestor.registrar_elemento("P1", "Pedido Normal", urgente=False)
    gestor.registrar_elemento("P2", "Pedido Urgente", urgente=True)
    assert gestor.buscar_por_codigo("P2") == "Pedido Urgente"
    assert gestor.atender_siguiente() == "Pedido Urgente"
    ultima = gestor.ultima_operacion()
    assert ultima is not None and ultima.accion == "atender"

def _nodos_a_lista(cabeza) -> list:
    valores = []
    actual = cabeza
    while actual is not None:
        valores.append(actual.dato)
        actual = actual.siguiente
    return valores


def _inorden_a_lista(arbol: ArbolBST) -> list:
    claves = []
    pares = arbol.recorrido_inorden()
    actual = pares.cabeza
    while actual is not None:
        claves.append(actual.dato.clave)
        actual = actual.siguiente
    return claves


def prueba_8_casos_rubrica() -> None:
    # Caso 1: Eliminar de una lista vacía -> retorna False sin error
    lista_vacia: ListaEnlazada[int] = ListaEnlazada()
    assert lista_vacia.eliminar(1) is False

    # Caso 2: Invertir recursivamente 1 -> 2 -> 3 -> 4 => 4 -> 3 -> 2 -> 1
    n1, n2, n3, n4 = nodo(1), nodo(2), nodo(3), nodo(4)
    n1.siguiente = n2
    n2.siguiente = n3
    n3.siguiente = n4
    invertida = invertir_lista(n1)
    assert _nodos_a_lista(invertida) == [4, 3, 2, 1]

    # Caso 3: Crear pedido, cancelarlo y deshacer => vuelve a EN_ESPERA
    pedido = Pedido(
        id=10,
        codigo_cliente=1,
        descripcion="Entrega prueba",
        valor=12000.0,
        barrio_destino="Centro",
        urgente=False,
    )
    assert pedido.estado == EstadoPedido.EN_ESPERA
    gestor_pedidos: GestorDomiRuta[Pedido] = GestorDomiRuta()
    gestor_pedidos.cancelar_pedido(pedido)
    assert pedido.estado == EstadoPedido.CANCELADO
    gestor_pedidos.deshacer()
    assert pedido.estado == EstadoPedido.EN_ESPERA

    # Caso 4: Encolar normal A, urgente B, normal C, urgente D y desencolar => B, D, A, C
    cp: ColaPrioridad[str] = ColaPrioridad()
    cp.encolar("A", urgente=False)
    cp.encolar("B", urgente=True)
    cp.encolar("C", urgente=False)
    cp.encolar("D", urgente=True)
    assert [cp.desencolar(), cp.desencolar(), cp.desencolar(), cp.desencolar()] == [
        "B",
        "D",
        "A",
        "C",
    ]

    # Caso 5: Insertar códigos 3, 14 y 25 en tabla hash (capacidad 11)
    th_col: tablahash[int, str] = tablahash(capacidad_inicial=11)
    for cod in (3, 14, 25):
        th_col.insertar(cod, f"Cod_{cod}")
    assert th_col.obtener(3) == "Cod_3"
    assert th_col.obtener(14) == "Cod_14"
    assert th_col.obtener(25) == "Cod_25"

    # Caso 6: Insertar 12 elementos en tabla hash de capacidad 11 -> redimensiona y conserva datos
    th_resize: tablahash[int, str] = tablahash(capacidad_inicial=11)
    cap_antes = th_resize._capacidad
    for i in range(1, 13):
        th_resize.insertar(i, f"Elem_{i}")
    assert th_resize._capacidad > cap_antes
    assert len(th_resize) == 12
    for i in range(1, 13):
        assert th_resize.obtener(i) == f"Elem_{i}"

    # Caso 7: Insertar en BST 50, 30, 70, 20, 40, 60, 80 y recorrer en inorden
    bst: ArbolBST[int, str] = ArbolBST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        bst.insertar(k, str(k))
    assert _inorden_a_lista(bst) == [20, 30, 40, 50, 60, 70, 80]

    # Caso 8: Eliminar raíz 50 (dos hijos) y recorrer en inorden
    assert bst.eliminar(50) is True
    assert _inorden_a_lista(bst) == [20, 30, 40, 60, 70, 80]


def ejecutar_todas_las_pruebas() -> None:
    casos = [
        ("Lista enlazada", prueba_lista_enlazada),
        ("Cola y cola de prioridad", prueba_cola_prioridad),
        ("Pila, hash, BST y directorio", prueba_pila_hash_bst_y_directorio),
        ("Gestor DomiRuta", prueba_gestor),
        ("8 casos de la rúbrica", prueba_8_casos_rubrica),
    ]
    for nombre, fn in casos:
        try:
            fn()
            print(f"[PASÓ] {nombre}")
        except AssertionError as exc:
            print(f"[FALLÓ] {nombre}: {exc}")
            raise
    print("Todas las pruebas de DomiRuta pasaron con éxito.")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()