# Gerenciador de tarefas (terminal)

Programa em Python para gerenciar tarefas pelo terminal. Projeto de estudo para praticar listas, dicionários, funções, arquivos e tratamento de erros.

## Funcionalidades

- Adicionar tarefas
- Listar tarefas com o status (`[ ]` pendente, `[x]` concluída)
- Marcar tarefas como concluídas
- Remover tarefas
- Salvar as tarefas em arquivo JSON (elas continuam lá quando o programa é aberto de novo)
- Tratamento de erros: o programa não quebra com entradas inválidas

   ```
## Exemplo de uso

```
1 - Adicionar tarefa
2 - Listar tarefas
3 - Concluir tarefa
4 - Remover tarefa
0 - Sair
Escolha: 2
1 - [x] Estudar Python
2 - [ ] Fazer exercícios

![Tela do programa](imagens/menu.png)

```

## Tecnologias

- Python 3
- Módulo `json` para salvar os dados

## O que aprendi

- Estruturas de dados: listas e dicionários
- Laços (`while`, `for`) e condições
- Funções e leitura/escrita de arquivos
- Tratamento de erros com `try/except`
- Git e GitHub, com um commit por etapa

## Próximos passos

- Organizar o código em funções
- Adicionar data limite e prioridade às tarefas