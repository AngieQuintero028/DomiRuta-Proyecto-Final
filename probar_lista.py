from estructuras.lista_enlazada import ListaEnlazada

lista = ListaEnlazada()
lista.insertar_inicio(10)
lista.insertar_final(20)

print(lista.obtener(0))
print(lista.obtener(1))
print(len(lista))