import socket

try:
    # IP ou domínio do alvo
    alvo = "scanme.nmap.org"
    porta = 80

    print(f"[*] Testando a porta {porta} no host {alvo}")

    # criação do socket 
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.settimeout(2.0)
    print(cliente)

    codigo_resposta = cliente.connect_ex((alvo, porta))

    if codigo_resposta == 0:
        print(f"[+] PORTA {porta} ABERTA")
        print(codigo_resposta)

    else:
        print(f"[-] PORTA {porta} FECHADA/FILTRDA")
        print(codigo_resposta)

    cliente.close()

except Exception as e:
    print("-" * 30)
    print("      ALERTA DE SISTEMA")
    print("-" * 30)
    print(f"Motivo: {type(e).__name__}")
    print(f"Mensagem: {e}")
    print("-" * 30)

finally:
    print("[*] Finalizado...")