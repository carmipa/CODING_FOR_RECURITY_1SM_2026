# Desafio Final: Mini Nmap

## Chegou a hora de construir o vaosso próprio Port Scanner do zero.abs

## 1. Solicite o IP alvo ao utilizador.
## 2. Solicite a porta incial e a porta final.
## 3. Utiliza o laço for com a função range().
## 4. Crie socket TCP para cada iteração, com um timeout muito agressivo(ex: 0.5)
## 5. Clean Output: O script só deve imprimir no ecrã as portas que retornam código 0 (Abertas).

##############################################################################################################################

import socket 
import subprocess
import ipaddress

def mini_nmap():

    try:

        ip_alvo = input("Digite o IP do alvo: ")
        ipaddress.ip_address(ip_alvo)
        
        portas_alvo = int(input("Digite a(as) porta(s) que deseja scannear (ex: 80, 443 ou 1-100): "))

        
            
    except:
        pass