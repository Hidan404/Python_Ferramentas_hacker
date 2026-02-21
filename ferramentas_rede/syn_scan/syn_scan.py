from scapy.all import IP, TCP, sr, L3RawSocket, conf, RandShort
import logging
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

import socket
import threading
import sys

def ip_resolver(host):
    """Resolve o nome do host para um endereço IP"""
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        print("Host não encontrado.")
        sys.exit(1)



def syn_scan(host, porta):
    """Realiza um SYN scan em uma porta específica"""
    pacote = IP(dst=host)/TCP(dport=porta, flags="S")
    resposta = sr(pacote, timeout=2, verbose=False)
    
    if resposta[0]:
        return "Aberta"
    return "Fechada"

def escanear_intervalo(host, porta_inicio, porta_fim):
    """Escaneia um intervalo de portas"""
    portas_abertas = []
    
    for porta in range(porta_inicio, porta_fim + 1):
        t = threading.Thread(target=syn_scan, args=(host, porta))
        t.start()
        t.join()
        if syn_scan(host, porta) == "Aberta":
            print(f"Porta {porta} está aberta.")
            portas_abertas.append(porta)
        else:
            print(f"Porta {porta} está fechada.")
    
    return portas_abertas

if __name__ == "__main__":
    alvo = input("Digite o IP alvo: ")
    alvo = ip_resolver(alvo)
    porta_ini = int(input("Digite a porta inicial: "))
    porta_fim = int(input("Digite a porta final: "))
    
    print(f"\nEscaneando {alvo}...")
    portas = escanear_intervalo(alvo, porta_ini, porta_fim)
    print(f"\nTotal de portas abertas: {len(portas)}")