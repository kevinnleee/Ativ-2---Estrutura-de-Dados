class No:
    def __init__(self, dado):
        self.dado = dado    
        self.esq = None       
        self.dir = None      
        
# estrutura de fila usando lista duplamente encadeada
class Lista:
    def __init__(self):
        self.inicio = None   
        self.fim = None     
        self.tamanho = 0     

    # adiciona no final da fila
    def inserir_final(self, valor):
        novo = No(valor)

        if self.tamanho == 0:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.dir = novo
            novo.esq = self.fim
            self.fim = novo

        self.tamanho += 1

    # remove do início da fila 
    def remover_inicio(self):
        if self.tamanho == 0:
            return None

        removido = self.inicio

        if self.tamanho == 1:
            self.inicio = None
            self.fim = None
        else:
            self.inicio = self.inicio.dir
            self.inicio.esq = None

        self.tamanho -= 1
        return removido.dado



class Processo:
    def __init__(self, nome, tempo):
        self.nome = nome     
        self.tempo = tempo  


# algoritmo de escalonamento Round Robin
def round_robin(fila, quantum):
    tempo = 0  # controla o tempo total da execução

    # continua enquanto houver processos
    while fila.tamanho > 0:
        processo = fila.remover_inicio()

        # executa apenas uma fatia de tempo (quantum)
        execucao = min(quantum, processo.tempo)

        print(f"t={tempo} -> {processo.nome} executa {execucao}")

        processo.tempo -= execucao
        tempo += execucao

        # se não terminou, volta para o final da fila
        if processo.tempo > 0:
            fila.inserir_final(processo)



def main():
    fila = Lista()

    qtd = int(input("Qtd: "))  

    for _ in range(qtd):
        nome = input("Nome: ")
        tempo = int(input("Tempo: "))
        fila.inserir_final(Processo(nome, tempo))

    quantum = int(input("Quantum: "))  

    # executa o Round Robin
    round_robin(fila, quantum)


if __name__ == "__main__":
    main()