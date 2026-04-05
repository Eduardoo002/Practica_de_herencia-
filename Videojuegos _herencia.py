class Videojuegos:
    def __init__(self, Nombre, precio, cantidad_de_jugadores):
        self.Nombre = Nombre
        self.precio = precio
        self.cantidad_de_Jugadores = cantidad_de_jugadores
    
    def montar_info(self):
        print(f" Este seria el nombre del juego {self.Nombre}, con el precio que es{self.precio}, y tienen sus jugadores que son {self.cantidad_de_Jugadores } ")


class Modo_Historia(Videojuegos):
    def __init__(self, Nombre, precio, cantidad_de_jugadores, misiones, narrativa):
        super().__init__(Nombre, precio, cantidad_de_jugadores)
        self.misiones = misiones 
        self.narrativa = narrativa
    
    def montar_info(self):
        print(f" Nombre de jueo es {self.Nombre}, Con el precio {self.precio} Con los jugadores {self.cantidad_de_Jugadores}, Con la mison {self.misiones} y la narrativa {self.narrativa} ")

class Difficultad(Videojuegos):
    def __init__(self, Nombre, precio, cantidad_de_jugadores, dificultad ):
        super().__init__(Nombre, precio, cantidad_de_jugadores)
        self.dificultad = dificultad
    def montar_info(self):
        print(f" El Nombre del juego es {self.Nombre}, Con suprecio {self.precio}, y la cantidad de los jugadores {self.cantidad_de_Jugadores}, Y con la dificultad, {self.dificultad} ")

class Enemigos(Videojuegos):
    def __init__(self, Nombre, precio, cantidad_de_jugadores, Zombis  ):
        super().__init__(Nombre, precio, cantidad_de_jugadores)
        self.zombis = Zombis 

    def montar_info(self):
        print(f"El nombre del juego es {self.Nombre}, Con el precio de {self.precio}, Con la cantidad de jugadores {self.cantidad_de_Jugadores} Con los enemigos de {self.zombis} " )


Modo_Historia1 = Modo_Historia("Fairy tail", "5000 colones", "4 jugadores", "Derrotar enemigos", "Medieval")
Difficultad1 = Difficultad ("Papa", "8000 colones", "2 jugadores", "Mestro"  )
Enemigos1 = Enemigos ("Zombi god", "15000 colones", "1 solo jugador", "Zombis" )


Modo_Historia1.montar_info()
Difficultad1.montar_info()
Enemigos1.montar_info()

