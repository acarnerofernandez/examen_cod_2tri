from tablero import Tablero

class Juego:
    def __init__(self):
        self.tablero = Tablero()
        #Todos lanzara ataque envian los disparos a las cordenadas indicadas en la tabla, del documento tablero
        self.lanzar_ataque(1, 0)
        self.lanzar_ataque(1, 1)
        self.lanzar_ataque(1, 2)
        self.lanzar_ataque(1, 3)
        self.lanzar_ataque(1, 2)
        self.lanzar_ataque(1, 4)


    def mostrar_resultado(self, resultado):
        #Definimos que 0 es agua 1 es tocado y 2 hundido
        if resultado == 0:
            print("Agua")
        elif resultado == 1:
            print("Tocado")
        elif resultado == 2:
            print("Hundido")

    def lanzar_ataque(self, x, y):
        #Enviamos el ataque a las cordenadas,
        # recibiremos 3 posibilidades 0 1 o 2 indicando el estado del barco y de la casilla
        print(f"Ataque a {x},{y}")
        casilla = self.tablero.casillero[x][y]

        resultado = casilla.recibir_disparo()

        self.mostrar_resultado(resultado)

if __name__ == "__main__":
    Juego()