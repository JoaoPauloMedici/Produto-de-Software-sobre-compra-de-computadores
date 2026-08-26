# João Paulo Médici & Kallil Alves Menezes
# UMC - Produto de Software
# Sistema de Compra de Computadores
import os, locale
from tabulate import tabulate

for loc in ('pt_BR.UTF-8', 'Portuguese_Brazil.1252', ''): #UTF 
    try: locale.setlocale(locale.LC_ALL, loc); break
    except locale.Error: pass

ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados.txt") #encurtamento para qualquer pc que tenha o arquivo txt
CABECALHO = ["ID","RAM","Gabinete","Processador","Placa Mãe","Placa de Vídeo","Armazenamento","Fonte","Preço"]
D1, carrinho = {}, [] #dicionario e variavel

def cls(): os.system('cls' if os.name == 'nt' else 'clear') # Limpar a tela
def pause(): input("ENTER para continuar.") #clique para continuar
def carregar_dados(): # abre e preenche o dicionario
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as f:
            for linha in list(f)[1:]:
                item = [c.strip() for c in linha.rstrip().split(",")]
                if len(item) >= 9:
                    D1[item[0]] = item[1:9] 
    except FileNotFoundError: #se o arquivo não for encontrado
        pass
    except Exception as e:
        print(f"Erro ao carregar: {e}"); pause(); exit()
def salvar_dados():#salva o dicionário D1 de volta no arquivo .txt, com tratamento de erros
    try:
        with open(ARQUIVO, 'w', encoding='utf-8') as f:    # faz o cabeçalho entrar na norma UTF-8
            f.write(",".join(CABECALHO) + "\n")
            for cod, d in D1.items():
                f.write(cod + "," + ",".join(d) + "\n")
    except Exception as e:
        print(f"Erro ao salvar: {e}")
def pedir_preco(atual=None): # impede de digitar texto no preço
    while True: 
        s = input(f"Preço{f' [{atual}]' if atual else ''}: ").strip()
        if atual and not s: return atual
        try: float(s); return s
        except ValueError: print("Preço inválido. Use números (ex: 3500.00).") #erro ao tentar colocar formatação de moeda diferente
def listar_computadores():
    if not D1:# se não houver computadores cadastrados, mostra mensagem e retorna False para voltar ao menu
        print("Nenhum computador cadastrado."); return False
    tabela = [[cod] + d for cod, d in D1.items()]
    print(tabulate(tabela, headers=CABECALHO, tablefmt="rounded_grid"))
    return True
def cadastrar_computador():# Verifica se o ID esta vazio e se cadastrar atualiza o txt
    cls()
    cod = input("ID: ").strip()
    if not cod: print("ID não pode ser vazio."); pause(); return #erro se o ID for vaziu e clica pra voltar a tela inicial
    if cod in D1: print("ID já cadastrado."); pause(); return
    campos = ["RAM","Gabinete","Processador","Placa Mãe","Placa de Vídeo","Armazenamento","Fonte"]
    D1[cod] = [input(f"{c}: ").strip() for c in campos] + [pedir_preco()]
    salvar_dados(); print("Cadastrado com sucesso."); pause()
def alterar_computador(): #CrUd altera o conteudo dos computadores se foi ou não encontrado
    cls()
    cod = input("ID do computador: ").strip()
    if cod not in D1: print("ID não encontrado."); pause(); return
    atual = D1[cod]
    print("\nPressione ENTER para manter o valor atual.") # mudança de produtos dependendo da escolha do cliente
    campos = ["RAM","Gabinete","Processador","Placa Mãe","Placa de Vídeo","Armazenamento","Fonte"]
    novo = [input(f"{n} [{atual[i]}]: ").strip() or atual[i] for i, n in enumerate(campos)] # se for o mesmo item não atualiza ele, mas se algum atualiza o txt é alterado
    D1[cod] = novo + [pedir_preco(atual[7])]
    salvar_dados(); print("Registro atualizado."); pause()
def excluir_computador(): # verifica o ID para excluir o pc escolhido
    cls()
    cod = input("ID a excluir: ").strip()
    if cod not in D1: print("ID não encontrado."); pause(); return
    if input("Confirmar exclusão? (S/N): ").upper() == "S":
        del D1[cod]
        if cod in carrinho: carrinho.remove(cod); print("Removido do carrinho também.")
        salvar_dados(); print("Excluído.")
    pause()
def adicionar_carrinho(): #verifica se o codigo ja ta no carrinho ou não
    cod = input("\nCódigo do computador: ").strip()
    if cod not in D1: print("Código inválido.")
    elif cod in carrinho: print("Já está no carrinho.")
    else: carrinho.append(cod); print("Adicionado ao carrinho.")
    pause()
def mostrar_carrinho():#carrinho de compras, mostrando apenas o ID, processador, placa de vídeo e preço, com formatação tabular
    cls()
    itens = [(cod, D1[cod]) for cod in carrinho if cod in D1] #busca os computadores no carrinho
    if not itens: print("Carrinho vazio."); pause(); return
    total = sum(float(d[7]) for _, d in itens) #calcula o total de itens e poe em R$( o d[7]é pelo preço estar na 7 posição)
    tabela = [[cod, d[2], d[4], f"R$ {float(d[7]):,.2f}"] for cod, d in itens]
    print(tabulate(tabela, headers=["Código","Processador","Placa de Vídeo","Preço"], tablefmt="rounded_grid"))
    print(f"\nTotal: R$ {total:,.2f}"); pause()
def menu_pagamento(): # definição dos pagamentos, 
    cls() 
    if not carrinho: print("Carrinho vazio."); pause(); return #erro carrinho vaziu
    print("\n[1] Pix  [2] Crédito  [3] Débito  [4] Boleto  [S] Voltar")
    op = input("Método de pagamento: ").upper()
    msgs = {"1":"PIX gerado: K2jISODOWAI99201KRIWajdEO102954321 .","2":"Cartão de Crédito confirmado \n 5500 4321 5678 0987 Master Card .","3":"Cartão de Débito Aprovado.","4":"Boleto gerado: \n 1234567890 00000000 16546754 23621578875 0987895643-0."}
    if op in msgs: print(f"\n{msgs[op]}")
    elif op != "S": print("Opção inválida.")#não selecionou nenhyna
    pause()
# =====================================
# PROGRAMA PRINCIPAL
# =====================================
carregar_dados()
MENU = """
********Sistema de Compra de Computadores********
[1] Ver computadores  [2] Carrinho  [3] Pagamento
[4] Cadastrar  [5] Alterar  [6] Excluir  [S] Sair
"""
while True:
    cls(); print(MENU)
    op = input("Opção: ").upper()
    if op == "1":
        cls()
        if listar_computadores(): adicionar_carrinho()
        else: pause()
    elif op == "2": mostrar_carrinho()
    elif op == "3": menu_pagamento()
    elif op == "4": cadastrar_computador()
    elif op == "5": alterar_computador()
    elif op == "6": excluir_computador()
    elif op == "S": print("Programa encerrado."); break
    else: print("Opção inválida."); 
    pause()