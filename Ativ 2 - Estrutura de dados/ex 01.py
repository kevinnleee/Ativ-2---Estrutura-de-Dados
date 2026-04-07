class No:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None
        
class Lista:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    # a) inserir(dado) 

    def inserir_inicio(self, valor):
        # aqui eu crio um novo nó com o valor informado
        novo = No(valor)
        # lista = 0, o no vira o fim 
        if self.tamanho == 0:
            self.fim = novo
        else:
            novo.dir = self.inicio
            self.inicio.esq = novo
        self.inicio = novo
        self.tamanho += 1
        
    def inserir_final(self, valor):
        # aqui eu crio um novo nó com o valor informado
        novo = No(valor)
        if self.tamanho == 0: # lista = 0, o no vira o inicio e o fim temporariamente 
            self.fim = novo
            self.inicio = novo
        else:
            # aqui eu faço o último elemento apontar para o novo
            self.fim.dir = novo
            novo.esq = self.fim
            
        self.fim = novo
        self.tamanho += 1  

    # b) inserir(posicao, dado)
    def inserir_posicao(self, posicao, valor):
        if posicao <= 1:   # insere no inicio
            self.inserir_inicio(valor)
            return

        if posicao > self.tamanho: # insere no final
            self.inserir_final(valor)
            return

        novo = No(valor)
        aux = self.inicio

        for i in range(1, posicao - 1): # percorre a lista e encaixa no meio
            aux = aux.dir

        novo.dir = aux.dir
        novo.esq = aux
        aux.dir.esq = novo
        aux.dir = novo

        self.tamanho += 1

    # c) imprimir()
    def imprimir(self): # Percorre a lista do início ao fim
        aux = self.inicio
        while aux:
            print(aux.dado, end=" ")
            aux = aux.dir

    def pesquisar(self, valor):
        aux = self.inicio
        while aux:
            if aux.dado == valor: # Procura um valor na lista
                return aux
            aux = aux.dir
        return None

    # d) remover(dado)
    def remover(self, valor):
        aux = self.pesquisar(valor)
        
        if aux:
            if self.tamanho == 1:
                self.inicio = None
                self.fim = None
            elif aux == self.inicio:
                aux.dir.esq = None
                self.inicio = aux.dir
                aux.dir = None
            elif aux == self.fim:
                aux.esq.dir = None
                self.fim = aux.esq
                aux.esq = None
            else:
                aux.esq.dir = aux.dir
                aux.dir.esq = aux.esq
                aux.esq = None
                aux.dir = None
            self.tamanho -= 1


lista = Lista()

lista.inserir_final(10)
lista.inserir_final(20)
lista.inserir_final(30)

lista.inserir_posicao(1, 40)

lista.imprimir()