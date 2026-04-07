class No:
    def __init__(self, nome, prioritario):
        self.nome = nome
        self.prioritario = prioritario
        self.esq = None
        self.dir = None
        
class Lista: 
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.fim_prioridade = None
        self.tamanho = 0

    def inserir(self, nome, prioritario):  
        novo = No(nome, prioritario)

        # lista vazia
        if self.tamanho == 0:
            self.inicio = novo
            self.fim = novo

            if prioritario:
                self.fim_prioridade = novo

        # elemento comum vai para o final
        elif not prioritario:
            self.fim.dir = novo
            novo.esq = self.fim
            self.fim = novo

        # elemento prioritário
        else:
            # se não existe prioritário ainda
            if self.fim_prioridade is None:
                novo.dir = self.inicio
                self.inicio.esq = novo
                self.inicio = novo
                self.fim_prioridade = novo
            else:
                # insere após o último prioritário
                novo.dir = self.fim_prioridade.dir
                novo.esq = self.fim_prioridade

                if self.fim_prioridade.dir:
                    self.fim_prioridade.dir.esq = novo
                else:
                    self.fim = novo

                self.fim_prioridade.dir = novo
                self.fim_prioridade = novo

        self.tamanho += 1


    def atender(self):
        # verifica se a fila está vazia
        if self.tamanho == 0:
            return None

        removido = self.inicio

        # apenas um elemento
        if self.tamanho == 1:
            self.inicio = None
            self.fim = None
            self.fim_prioridade = None
        else:
            # avança o início
            self.inicio = self.inicio.dir
            self.inicio.esq = None

            # verifica se o removido era prioritário
            if removido == self.fim_prioridade:
                self.fim_prioridade = None

        self.tamanho -= 1
        return removido.nome


    def exibir(self):
        atual = self.inicio
        while atual:
            print(atual.nome, "-", atual.prioritario)
            atual = atual.dir

    def buscar(self, nome):
        atual = self.inicio
        pos = 1

        while atual:
            if atual.nome == nome:
                print("Posição:", pos, "-", "Prioritário" if atual.prioritario else "Comum")
                return
            atual = atual.dir
            pos += 1

        print("Não encontrado")


lista = Lista()

lista.inserir("Carlos", False)  
lista.inserir("Ana", True)      
lista.inserir("Beatriz", False) 
lista.inserir("Pedro", True)    

print("Fila")
lista.exibir() 

print("Buscador")
lista.buscar("Carlos")

print("Atendendo primeiro")
print("Atendendo agora:", lista.atender())

print("Fila após atendimento")
lista.exibir()