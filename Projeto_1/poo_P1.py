class Cliente: #classe criada

    def __init__(self, nome, idade, saldo): #construtor para inicializar os atributos do cliente
       
        self.__nome = nome  #atributos privados; encapsulamento (uso de 2 underlines)
        self.__idade = idade
        self.__saldo = saldo

    def mostrar_informacoes(self): #mostrar as informações do cliente
        print(f"Cliente: {self.__nome}, Idade: {self.__idade}, Saldo: R$ {self.__saldo:.2f}")

    def atualizar_saldo(self, valor): #saldo do cliente
        self.__saldo += valor

#teste da classe (saber se deu certo)
cliente1 = Cliente("João Silva", 30, 1000.0)
cliente1.mostrar_informacoes()
cliente1.atualizar_saldo(500.0)
cliente1.mostrar_informacoes()

