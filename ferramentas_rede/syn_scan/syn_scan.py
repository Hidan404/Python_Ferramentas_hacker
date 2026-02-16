from scapy.all import IP, TCP, sr, L3RawSocket, conf, RandShort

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
        resultado = syn_scan(host, porta)
        if resultado == "Aberta":
            portas_abertas.append(porta)
            print(f"Porta {porta}: {resultado}")
    
    return portas_abertas

if __name__ == "__main__":
    alvo = input("Digite o IP alvo: ")
    porta_ini = int(input("Digite a porta inicial: "))
    porta_fim = int(input("Digite a porta final: "))
    
    print(f"\nEscaneando {alvo}...")
    portas = escanear_intervalo(alvo, porta_ini, porta_fim)
    print(f"\nTotal de portas abertas: {len(portas)}")