# Somatório de Vendas

Projeto de aprendizagem em **Python e openpyxl** para registrar vendas por vendedor e atualizar fórmulas de soma em planilhas Excel. O programa recebe o nome e o valor pelo terminal.

> **Em desenvolvimento.** A mensagem `Venda adicionada` confirma uma alteração em memória. O programa ainda não salva o arquivo. Ao encerrar a execução, a alteração é perdida.

## Como funciona

1. O programa lê os cabeçalhos da primeira linha da aba e associa cada nome à sua coluna.
2. Ao receber o nome do vendedor, ignora diferenças entre maiúsculas e minúsculas e espaços nas extremidades. Só pede o valor se encontrar o vendedor.
3. Aceita valores com vírgula ou ponto decimal, como `150,50` ou `150.50`. Rejeita zero, números negativos e textos que não consegue converter em número.
4. A função `registrar_venda(aba, coluna, nova_venda)` trabalha com uma coluna por chamada. Em uma coluna vazia abaixo do cabeçalho, escreve a primeira venda na linha 2 e a fórmula de soma na linha 3.
5. Nas vendas seguintes, verifica se a célula abaixo da fórmula está livre. Se estiver, substitui a fórmula pelo valor da venda e escreve a soma atualizada na linha seguinte. Se estiver ocupada, recusa o lançamento.

## Como experimentar no Windows

Use a versão da branch `main` e uma **planilha fictícia**. Os comandos abaixo são para o PowerShell, na pasta do projeto, com Python instalado.

### 1. Preparar o ambiente

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

### 2. Preparar uma planilha de demonstração

Crie o arquivo `exemplo.xlsx` na pasta do projeto. Dê à aba o nome `Vendas`, escreva `Ana` em `A1` e deixe o restante da aba vazio. Salve a planilha.

Em `somatorio.py`, ajuste as duas linhas que abrem o arquivo e selecionam a aba para usar esses nomes fictícios.

~~~python
planilha = load_workbook("exemplo.xlsx")
aba = planilha["Vendas"]
~~~

### 3. Executar pelo terminal

~~~powershell
.\.venv\Scripts\python.exe .\somatorio.py
~~~

Exemplo ilustrativo de uma primeira venda com dados fictícios

~~~text
Nome do vendedor: Ana
Digite o valor da venda:150,50
Venda adicionada
Vendedor Encontrado!
Coluna A
~~~

Nesse exemplo, o programa coloca o valor numérico `150.5` em `A2` e a fórmula `=SUM(A2:A2)` em `A3`, em memória. Se você abrir o arquivo no Excel depois da execução, verá apenas o cabeçalho original.

## Limitações atuais

- O arquivo e a aba são definidos no código. Importar o módulo também abre a planilha e inicia a leitura pelo terminal.
- Cada execução solicita um único lançamento. Ainda não há gravação em disco nem registro conjunto em duas colunas.
- Use cabeçalhos de texto únicos. O programa trata a primeira fórmula encontrada na coluna como o somatório e não confere o total recalculado pelo Excel.
- A validação monetária ainda permite valores especiais como `NaN` e `inf`. O projeto ainda não possui testes automatizados.

## Próximos passos

- [ ] Registrar cada venda de Gabriel nas colunas C (loja) e E (controle individual) em uma única operação. Se um lançamento falhar, preservar os valores e as fórmulas das duas colunas. Contabilizar a venda na receita da loja apenas uma vez, pela coluna C.
- [ ] Separar a execução pelo terminal das funções de registro e permitir configurar arquivo e aba sem editar o código.
- [ ] Implementar o salvamento seguro e verificar o comportamento em caso de falha.
- [ ] Ampliar a validação de valores e da estrutura da planilha e criar testes automatizados com dados fictícios.

## Evoluções planejadas

- Interface gráfica com seleção de vendedor em uma lista.
- Controle de Montagens com identificação do montador, consulta mensal e totais separados da receita de vendas.
- Acompanhamento de comissões após a definição das regras de cálculo.

## Aprendizado

O projeto aplica funções parametrizadas, dicionários, validação de entradas e tratamento de exceções a uma rotina do varejo. O desenvolvimento usa Git e GitHub para organizar mudanças em branches e revisá-las por meio de pull requests.

## Dados de demonstração

Use planilhas fictícias para estudo e demonstrações. Planilhas reais da empresa, dados de clientes, credenciais e backups da operação não devem ser incluídos no repositório.

## Autor

**Gabriel Victor**, estudante de Engenharia de Software.

[LinkedIn](https://www.linkedin.com/in/gabriel-victor-1a041b3b9/) · [GitHub](https://github.com/gv8407940-arch)
