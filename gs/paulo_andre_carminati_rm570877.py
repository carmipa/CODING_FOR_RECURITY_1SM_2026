# Importa a biblioteca 'datetime' para pegar data e hora do relatório
import datetime
# Importa a biblioteca 'socket' para testar portas de rede
import socket
# Importa a biblioteca 'subprocess' para executar o comando ping
import subprocess
# Importa a biblioteca 'sys' para encerrar o programa com sys.exit()
import sys
# Importa a biblioteca 'os' para identificar o SO e limpar a tela do terminal
import os
# Importa a biblioteca 'ipaddress' para validar se o IP digitado é válido
import ipaddress


# Função para limpar a tela do terminal (Compatível com Windows e Linux/macOS)
def limpar_tela():
    if os.name == "nt":
        os.system("cls")  # Windows
    else:
        os.system("clear")  # Linux / macOS


# Função obrigatória: verifica se o host está online usando 1 ping
def verificar_host(ip):
    # Se for Windows, usa '-n'. Se for Linux/macOS, usa '-c'
    parametro_ping = "-n" if os.name == "nt" else "-c"

    resultado = subprocess.run(
        ["ping", parametro_ping, "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    if resultado.returncode == 0:
        return True
    else:
        return False


# Função obrigatória: faz scan somente das portas críticas definidas na prova
def scan_critico(ip):
    portas_criticas = [21, 22, 80, 443, 3389]
    portas_abertas = []

    # Percorre as portas e testa uma por uma
    for porta in portas_criticas:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        resultado = sock.connect_ex((ip, porta))

        if resultado == 0:
            portas_abertas.append(porta)

        sock.close()

    return portas_abertas


# Função obrigatória: calcula o risco com base nas portas encontradas abertas
def calcular_risco(portas_abertas):
    if 22 in portas_abertas or 3389 in portas_abertas:
        return "CRÍTICO"
    elif 21 in portas_abertas or 80 in portas_abertas:
        return "ALTO"
    else:
        return "BAIXO"


# Função para montar o texto do relatório com data/hora
def criar_relatorio(ip, portas_abertas, risco):
    data_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    relatorio = (
        "[" + data_hora + "] IP: " + ip
        + " | Portas abertas: " + str(portas_abertas)
        + " | Risco: " + risco
    )
    return relatorio


# Função para exibir o menu principal na tela
def exibir_menu():
    menu = """
====================================================================================

------------------------------- SOC THREAT TRIAGE ----------------------------------


------------------------ Paulo André Carminati RM570877---------------------------- 


====================================================================================

- [1] Analisar novo IP Completo (Ping + Scan + Risco)

- [2] Teste Rápido (Apenas Ping)

- [3] Ver Histórico da Sessão

- [4] Sair

====================================================================================
"""
    print(menu)


# Função para tratar erro quando o usuário digita letra no menu
def erro_entrada_menu():
    erro_menu = """
[x] -------------------- Erro de Entrada -------------------- [x]


Digite apenas números no menu (1, 2, 3 ou 4).


[x] ---------------------------------------------------------- [x]
"""
    print(erro_menu)
    print("")
    input("Pressione ENTER para continuar...")
    print("")


# Função para avisar quando o usuário digita um IP inválido
def erro_ip_invalido():
    erro_validacao_ip = """

[x] ------------- Endereço IP Inválido ------------- [x]


 Por favor, insira um endereço IP válido para continuar.
 Exemplo: 192.168.1.1


[x]------------------------------------------------- [x]

"""
    print(erro_validacao_ip)


# Função para pedir o IP e validar com ipaddress antes de continuar
def pedir_ip():
    while True:
        ip = input("Digite o endereço IP: ").strip()

        try:
            ipaddress.ip_address(ip)
            return ip

        except ValueError:
            erro_ip_invalido()


# Função para tratar opção inválida do menu
def opcao_invalida():
    invalido = """
[!] ------------------- Opção Inválida ------------------- [!]


Escolha uma opção válida: 1, 2, 3 ou 4.


[!] ------------------------------------------------------- [!]
"""
    print(invalido)
    print("")
    input("Pressione ENTER para tentar novamente...")
    print("")


# Opção 1: análise completa (Ping + Scan + Risco)
def analise_completa(historico_triagem):
    print("")
    print("\n[+] ---------- Análise Completa de IP ---------- [+]\n")
    print("")
    ip = pedir_ip()

    vivo = verificar_host(ip)

    if vivo is False:
        print("")
        print("\n[x] Host OFFLINE. Análise completa abortada.\n")
        print("")
        input("Pressione ENTER para voltar ao menu...")
    else:
        portas_abertas = scan_critico(ip)
        risco = calcular_risco(portas_abertas)
        relatorio = criar_relatorio(ip, portas_abertas, risco)

        historico_triagem.append(relatorio)
        print("")
        print("\n[+] ---------- Relatório Gerado ---------- [+]\n")
        print("")
        print(relatorio)
        print("")
        input("\nPressione ENTER para voltar ao menu...")
        print("")


# Opção 2: teste rápido (somente ping)
def teste_rapido():
    print("\n[+] ---------- Teste Rápido ---------- [+]\n")
    ip = pedir_ip()

    vivo = verificar_host(ip)

    if vivo:
        print("\n[+] Host ONLINE\n")
        print("")
    else:
        print("\n[x] Host OFFLINE\n")
        print("")
    input("Pressione ENTER para voltar ao menu...")


# Opção 3: ver histórico da sessão
def ver_historico(historico_triagem):
    print("\n[+] ---------- Histórico da Sessão ---------- [+]\n")
    print("")
    if len(historico_triagem) == 0:
        print("Histórico vazio nesta sessão.")
        print("")
    else:
        for relatorio in historico_triagem:
            print(relatorio)

    input("\nPressione ENTER para voltar ao menu...")


# Opção 4: encerrar o programa
def encerrar_sistema():
    print("")
    sair = """
[x] ---------------- Encerrando Sistema ---------------- [x]
"""
    print(sair)
    print("")
    sys.exit()


# Bloco principal do programa
if __name__ == "__main__":
    # Lista em memória para guardar os relatórios da sessão
    historico_triagem = []

    # Loop principal do menu
    while True:
        limpar_tela()
        exibir_menu()

        # Tratamento de exceção: se digitar letra no menu, captura ValueError
        try:
            print("")
            escolha = int(input("Opção: "))
            limpar_tela()

        except ValueError:
            erro_entrada_menu()
            continue

        if escolha == 1:
            analise_completa(historico_triagem)

        elif escolha == 2:
            teste_rapido()

        elif escolha == 3:
            ver_historico(historico_triagem)

        elif escolha == 4:
            encerrar_sistema()

        else:
            opcao_invalida()
