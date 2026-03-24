class Casilla:
    def __init__(self, nave):
        #cogemos las casillas de tablero si en tablero ponia Casilla('agua') el nombre sera agua
        # si ponia Casilla('por1') el nombre sera por1, e indicamos con disparada false indicamos que no esta disparada
        self.nave = nave
        self.disparada = False

    def recibir_disparo(self):

    # lo que hace esta funcion es ver si ya esta disparada la casilla, si la respuesta es que si,
    # mira si es un barco o agua, si es barco lo identifica y posteriormente te dice que ya disparaste a esa casilla
    # y si es el barco x o si es agua
        if self.disparada == True:
            if self.nave != 'agua':
                print(f'Casilla ya disparada con {self.nave.nombre},de tipo {self.nave.tipo},con {self.nave.vida} vidas ')
                self.disparada = True

            else:
                print( f'Casilla ya disparada es de agua')
                self.disparada = True

        # si la casilla es agua y no esta disparada responde con 0 indicando que es agua
        if self.nave == 'agua':
           self.disparada = True
           return 0

        # si no estaba disparada y es un barco le manda el disparo a nave
        if self.disparada == False:
            resultado = self.nave.recibir_disparo()
            self.disparada = True
            return resultado





