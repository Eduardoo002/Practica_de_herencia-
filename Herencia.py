class Transporte:
    def __init__(self, marca, modelo, color, llantas, cantidad_de_personas):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.llantas = llantas
        self.cantidad_de_personas = cantidad_de_personas
    
    def mostrar_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}, Llantas: {self.llantas}, Personas: {self.cantidad_de_personas}")


class Carro(Transporte):
    def __init__(self, marca, modelo, color, llantas, cantidad_de_personas, puertas):
        super().__init__(marca, modelo, color, llantas, cantidad_de_personas)
        self.puertas = puertas

    def mostrar_info(self):
        print(f"Carro: {self.marca}, {self.modelo}, Color: {self.color}, Llantas: {self.llantas}, Puertas: {self.puertas}")


class Motocicleta(Transporte):
    def __init__(self, marca, modelo, color, llantas, cantidad_de_personas, cilindraje):
        super().__init__(marca, modelo, color, llantas, cantidad_de_personas)
        self.cilindraje = cilindraje

    def mostrar_info(self):
        print(f"Moto: {self.marca}, {self.modelo}, Color: {self.color}, Cilindraje: {self.cilindraje}")


class Bicicleta(Transporte):
    def __init__(self, marca, modelo, color, llantas, cantidad_de_personas, patrocinador):
        super().__init__(marca, modelo, color, llantas, cantidad_de_personas)
        self.patrocinador = patrocinador

    def mostrar_info(self):
        print(f"Bicicleta: {self.marca}, {self.modelo}, Color: {self.color}, Patrocinador: {self.patrocinador}")


# Objetos
tipo1 = Carro("Toyota", "Delux", "Rojo", "Nuevas", "4", "4 puertas")
tipo2 = Motocicleta("BMW", "Ninja", "Negro", "Viejas", "2", "250cc")
tipo3 = Bicicleta("MTB", "Oiz", "Azul", "De Montaña", "1", "Redbull")

tipo1.mostrar_info()
tipo2.mostrar_info()
tipo3.mostrar_info()