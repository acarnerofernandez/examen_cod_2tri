class Nave:
    def __init__(self, nombre, tipo, vida):
        # NAve recoge el nombre, tipo, la vida(longitud) y si esta hundido o no
        self.nombre = nombre
        self.tipo = tipo
        self.vida = vida
        self.hundido = False
        self.TOCADO = 1
        self.HUNDIDO = 2



    def recibir_disparo(self):
        #Aqui recibe el disparo de casilla y analiza lo ocurrido, si el barco ya estyaba hundido devuelce hundido,
        # si no le resta una vida al barco,
        # si la vida lega a 0 el barco se hunde, si no te dice tocado y las vidas que quedan
        if self.hundido:
            return self.HUNDIDO

        self.vida -= 1
        if self.vida <= 0:
            self.hundido = True
            print(f"{self.nombre} hundido")
            return self.HUNDIDO
        else:
            print(f"{self.nombre} tocado. Vida restante: {self.vida}")
            return self.TOCADO