from abc import ABC, abstractmethod #importando classe abistrata

class SomAnimal(ABC): #interface
    @abstractmethod
    def emitir_som(self):
        pass

class Animal():
    def __init__(self,nome,idade):
        self.__nome = nome
        self.__idade = idade    
        
    def apresentar(self):
        print("Olá, meu nome é %s tenho %d anos" % (self.__nome,self.__idade))
    
    @abstractmethod
    def emitir_som(self):
        pass

class Cachorro(Animal,SomAnimal):
    def __init__(self, nome, idade ,raca):
        super().__init__(nome, idade)
        self.__raca = raca


    def emitir_som(self):
        print("Au au")

class Gato(Animal,SomAnimal):
    def __init__(self, nome, idade ,cor):
        super().__init__(nome, idade)
        self.__raca = cor

    def emitir_som(self):
        print("Miau")   

class Papagaio(Animal,SomAnimal):
    def __init__(self, nome, idade ,cor):
        super().__init__(nome, idade)
        self.__raca = cor 

    def emitir_som(self):
        print("Oi bunitão")

c1=Cachorro("Rex",4,"Vira Lata")
g1=Gato("Mimi",1,"Branco")
p1=Papagaio("Loro",2,"Verde")

c1.apresentar()
c1.emitir_som()
g1.apresentar()
g1.emitir_som()
p1.apresentar()
p1.emitir_som()