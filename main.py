import os

class Tarefa:
    def __init__(self, id, titulo,descricao):
        self.id = id
        self.descricao = descricao
        self.titulo = titulo
        self.status = False
        pass

    def getTarefa(self):
        dados = {
            'id': self.id,
            'titulo': self.titulo,
            'descricao': self.descricao,
        }
        if self.status == False:
            dados['status'] = 'A CONClUIR'

        elif self.status == True:
            dados['status'] = 'CONClUIDA'

        return dados

    def setStatus(self, status):
        self.status = status
        return True
        
def pedirDados():
    dados = {
    }

    dados['id'] = input('Digite o  ID da tarefa: ')
    dados['titulo'] = input('Digite o Título da tarefa: ')
    dados['descricao'] = input('Digite a descrição da tarefa: ')

    return dados
   
def cadastrarTarefa(array):

    dados = pedirDados()

    id = dados['id']
    titulo = dados['titulo']
    descricao = dados['descricao']
    

    tarefa = Tarefa(id, titulo, descricao)

    array.append(tarefa)



def listarTarefa(array):
    if array == []:
        print('Lista vazia!')
    for tarefa in array:
        dados = tarefa.getTarefa()
        print('ID: {:<3} Status: {:<10} Titulo: {:<20} Descrição: {:<40}'.format(dados['id'],dados['status'],dados['titulo'],dados['descricao']))


def procurarID(array, id):
    if array == []:
        return False
    for tarefa in array:
        dados = tarefa.getTarefa()
        if dados['id'] == id:
            return dados

def mudarStatus(array, id):
    if array == []:
        return False
    for tarefa in array:
        dados = tarefa.getTarefa()
        if dados['id'] == id:
            tarefa.setStatus(True)
            print('Tarefa Concluida')
        else:
            print('Tarefa não encontrada')
            return
def concluirTarefa(array):

    id = input("Digite o id: ")
    dados = procurarID(array, id)
    if dados == False:
        print("Id nao encontrado. Digite um id valido")
        return
    mudarStatus(array, id)
    return



def removerTarefa():
    id = input('Digite o ID')

    return

def Menu():
    print("---- Menu -----\n")
    print("1-Cadastrar nova tarefa: ")
    print("2-Listar tarefas: ")
    print("3-Concluir tarefa: ")
    print("4-Remover tarefa: ")
    print("0- Encerrar programa: ")
    print("Escolha uma opcao acima: ", end='')

def main():
    tarefas = []

    opcao = None
    while opcao != 0:
        Menu()
        opcao = input()
        match opcao:
            case '1':
                cadastrarTarefa(tarefas)

            case '2':
                listarTarefa(tarefas)
            case '3':
                concluirTarefa(tarefas)

            case '4':
                removerTarefa(tarefas)
            case '0':
                break;

            case _:
                print("Digite um valor valido!\n")


main()