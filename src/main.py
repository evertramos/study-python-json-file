
# Writen by Evert Ramos

# Import print functions
from utils.print import sucesso, aviso, padrao, erro, pergunta
import json

# Escrever suas funções aqui
def main():
    parar = False
    while not parar:
        nome = input('Entre com o nome do contato: ')
        telefone = input('Entre com o telefone do contato: ')
        dicionario = ler_arquivo()
        dicionario[nome] = telefone
        escrever_arquivo(dicionario)
        continuar = input('Deseja adicionar outro contato? (s/n): ')
        if continuar.lower() != 's':
            parar = True

def ler_arquivo():
    agenda = {}
    try:
        with open('arquivo_db.json', 'r') as f:
            agenda = json.load(f)
            f.close()
            return agenda
    except FileNotFoundError:
        escrever_arquivo(agenda)
        return agenda

def escrever_arquivo(arquivo: dict):
    with open('arquivo_db.json', 'w') as f:
        json.dump(arquivo, f)
        f.close()
        return arquivo

# Menu da aplicação
while True:
    print()
    padrao('Menu Principal:')
    padrao('1. Listar Usuários')
    padrao('2. Cadastrar Usuário')
    padrao('3. Excluir Usuário')
    padrao('0. Sair')
    print()
    padrao('00. Para sair em qualquer tela!')
    print()

    try:
        escolha = int(pergunta('Escolha uma opção: '))
        print('<fim [Menu]')
        print() 
    except ValueError:
        erro('Entrada inválida, por favor insira um número.')
        continue

    if escolha == 0:
        break
    elif escolha == 1:
        agenda = ler_arquivo()
        print(agenda)
    elif escolha == 2:
        main()
    else:
        print('Opção inválida, tente novamente.')

print('Programa encerrado.')