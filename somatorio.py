from openpyxl import load_workbook

def registrar_venda(aba, coluna, nova_venda):

 #------------1º Etapa: Verificação de validade do valor: se string ou número -------------#
    try:
        if isinstance(nova_venda, str):
            nova_venda = nova_venda.strip().replace(",", ".")

        nova_venda = float(nova_venda)

    except(ValueError,TypeError):
        print("Erro: informe um valor numérico válido")
        return False

 #-----------2º Etapa: Verificação de validade do valor: se positivo ou falso --------------#
    if nova_venda <= 0:
        print("Erro: insira um valor positivo e maior que 0")
        return False

#----------3º Etapa: Análise da existência ou não de vendas na coluna --------------------#
    tem_vendas = False
    tem_somatorio = False
    for celula in aba[coluna]:

        if celula.row >= 2: #2 = linha que começa a haver dados de venda em uma planilha
            if celula.value is not None and celula.data_type == "n":
                tem_vendas = True

            if celula.value is not None and celula.data_type == "f":
                tem_somatorio = True

 #----------4º Etapa: Alteração da célula com a fórmula --------------------#

    if tem_vendas == False and tem_somatorio == False:
        primeira_venda = 2
        linha_somatorio = 3

        #Formula de Soma
        somatorio = f"=SUM({coluna}2:{coluna}{primeira_venda})"

        #Definicao de local para primeira venda
        aba[f"{coluna}{primeira_venda}"] = nova_venda

        #Definicao de local para somatório
        aba[f"{coluna}{linha_somatorio}"] = somatorio

        return True

    for celula in aba[coluna]:
        if celula.data_type == "f":
            linha_somatorio = celula.row
            ultima_venda = celula.row - 1
            nova_linha_somatorio = linha_somatorio + 1

            print("Formula Encontrada:", celula.coordinate, celula.value)
            print("Ultima venda:", ultima_venda)

            #Formula de Soma
            somatorio = f"=SUM({coluna}2:{coluna}{linha_somatorio})"

            if aba[f"{coluna}{nova_linha_somatorio}"].value is not None:
                print("Erro: próxima célula já está ocupada!")
                return False

            #Substituir o somatório antigo pela nova venda
            aba[f"{coluna}{linha_somatorio}"] = nova_venda

            #Criar somatório na próxima linha
            aba[f"{coluna}{nova_linha_somatorio}"] = somatorio

            return True

    print("Erro: nenhum somatório encontrado nesta coluna!")
    return False


# -------------5ª Etapa: Qual planilha e qual aba está sendo usada ------------
planilha = load_workbook("Fevereiro25_teste.xlsx")
aba = planilha["Out 26"]

#------------- 6ª Etapa: Criação de dicionário com vendedores --------------#
colunas = {}

for celula in aba[1]:
    if celula.value is not None:
        colunas[celula.value.lower().strip()] = celula.column_letter

#---------- Recebimento dos vendedores que há de salvar venda ------------
vendedor = input("Nome do vendedor: ")
vendedor_padronizado = vendedor.lower().strip()

#---------- Verificação da existência do vendedor e também o registro da venda
if vendedor_padronizado in colunas:
    coluna_vendedor = colunas[vendedor_padronizado]
    nova_venda = input("Digite o valor da venda:")

    resultado = registrar_venda(aba, coluna_vendedor, nova_venda)
    if resultado:
        print("Venda adicionada")
    else:
        print("Não foi possível realizar o registro")
    print("Vendedor Encontrado!")
    print(f"Coluna {coluna_vendedor}")
else:
    print("Erro! Vendedor não encontrado")