import json 


def carregar_tarefas(): #função criada para carregar os dados adicionados para o arquivo json
    try:
        with open('tarefas.json', 'r', encoding='utf-8') as arquivo: 
            return json.load(arquivo)
    except FileNotFoundError: # na primeira vez que roda como ainda nao existe o arquivo json eu criei o try para que ele devolva com [] e o programa comece vazio
        return []


def salvar_tarefas(tarefas): #função criada para salvar os dados no arquivo json
    with open('tarefas.json', 'w', encoding='utf-8') as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)


tarefas = carregar_tarefas() #lista criada

while True:#laço de repetição para controle das tarefas
    print('\n1 - Adicionar tarefa ') #escolha de opções
    print('2 - Listar tarefas ')
    print('3 - Concluir tarefa ')
    print('4 - Remover tarefa ')
    print('0 - Sair')
    opcao = input('Escolha: ')#declaração da variavel opcao para seguir com o programa

    if opcao == '1':#caso a opcao escolhida seja a 1 de add tarefa 
        titulo = input('Título da tarefa: ')#programa solicita o titulo da tarefa
        if titulo.strip() == '':
            print('O título não pode ficar vazio. ')
        else:
            tarefas.append({'titulo': titulo, 'concluida': False})#programa add o titulo mencionado anteriormente como uma nova tarefa, a tarefa é adicionada com false pq ainda esta em aberto
            salvar_tarefas(tarefas)
            print('Tarefa Adicionada! ')#msg de tarefa adicionada
    elif opcao == '2':# caso a opcao escolhida seja a 2 o programa lista as tarefas
        if len(tarefas) == 0: # caso o tamanho da lista seja 0 o programa mostra a msg que nao possui nenhuma tarefa
            print('Nenhuma tarefa cadastrada. ')
        else:
            num = 1 #declaração de variaval que sera o contador de tarefas
            for n in tarefas: #laço de repetição para mostrar as tarefas
                if n['concluida']:#caso a tarefa esteja concluida o programa vai marcar um [x]
                    marca = '[x]'
                else:
                    marca = '[ ]'
                print('{} - {} {}'.format(num, marca, n['titulo']))#programa mostra o numero de tarefas, seu status e o nome.
                num += 1 #contador soma mais para listar a prox tarefa
    elif opcao == '3':
        if len(tarefas) == 0:
            print('Nenhuma tarefa cadastrada. ')
        else:
            num = 1
            for n in tarefas:
                if n['concluida']:
                    marca = '[x]'
                else:
                    marca = '[ ]'
                print('{} - {} {}'.format(num, marca, n['titulo']))
                num += 1
            try:
                numero = int(input('Número da tarefa a concluir: '))
                if numero >= 1 and numero <= len(tarefas):
                    indice = numero - 1
                    tarefas[indice]['concluida'] = True
                    salvar_tarefas(tarefas)
                    print('Tarefa concluída! ')
                else:
                    print('Número inválido. ')
            except ValueError:
                print('Digite um número válido. ')
        
    elif opcao == '4':
        if len(tarefas) == 0:
            print('Nenhuma tarefa cadastrada. ')
        else:
            num = 1
            for n in tarefas:
                if n['concluida']:
                    marca = '[x]'
                else:
                    marca = '[ ]'
                print('{} - {} {}'.format(num, marca, n['titulo']))
                num += 1
            try:
                numero = int(input('Número da tarefa a remover: '))
                if numero >= 1 and numero <= len(tarefas):
                    indice = numero - 1
                    tarefas.pop(indice)
                    salvar_tarefas(tarefas)
                    print('Tarefa removida! ')
                else:
                    print('Número inválido. ')
            except ValueError:
                print('Digite um número válido. ')
        
    elif opcao == '0':#caso a opcao escolhida seja 0 o programa da um break para para o primeiro laço de repetição
        print('Saiu')
        break
    else: #caso o user escreva alguma opção que nao exista
        print('Opção inválida. ')
    