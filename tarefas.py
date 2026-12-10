tarefas = []

while True:
    print('\n1 - Adicionar tarefa ')
    print('2 - Listar tarefas ')
    print('0 - Sair')
    opcao = input('Escolha: ')

    if opcao == '1':
        titulo = input('Título da tarefa: ')
        tarefas.append({'titulo': titulo, 'concluída': True})
        print('Tarefa Adicionada! ')
    elif opcao == '2':
        if len(tarefas) == 0:
            print('Nenhuma tarefa cadastrada. ')
        else:
            num = 1
            for n in tarefas:
                print('{} - {}'.format(num, n['titulo'] ))
                num += 1
        
    elif opcao == '0':
        print('Saiu')
    else:
        print('Opção inválida. ')
    