class Animal:
    def __init__(self, sonido, raza, pelo ):
        self.sonido = sonido 
        self.raza = raza
        self.pelo = pelo
    
    def mostar_info(self):
        print(f" Sonido: {self.sonido}, Raza: {self.sonido}, El pelo es {self.pelo} ")


class Perro(Animal):
    def __init__(self, sonido, raza, pelo, jugar, rascarse):
        super().__init__(sonido, raza, pelo,)
        self.jugar = jugar
        self.rascarse = rascarse 

    def mostar_info(self):
        print(f" El sonido que hace el perro es: {self.sonido}, De la raza: {self.raza}, Con el pelo: {self.pelo}, Y juega con la : {self.jugar}, Tambien le gusta: {self.rascarse}") 

class Gato(Animal):
    def __init__(self, sonido, raza, pelo , lamerse):
        super().__init__( sonido, raza, pelo)
        self.lamerse = lamerse

    def mostar_info(self):
        print(f"El sonido de el gato es: {self.sonido}, Con la raza que es : {self.raza}, Con el pelo que es: {self.pelo}, y la cualidad de: {self.lamerse} " )
    


tipo1 = Perro("Woof", "Roudwailer", "Lizo", "Con la pelota", "Racarse" )
tipo2 = Gato("Mau", "Perza", "Melena", " lamrse ")

tipo1.mostar_info()
tipo2.mostar_info()