import socket
import threading



'''class PortaScanner():
    def __init__(self,host, porta_inicial, porta_final):
        self.host = host
        self.porta = porta_inicial
        self.porta_f = porta_final
        
        
    
    def escanea_portas(self,porta):
        sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sock.settimeout(1)
        
        if sock.connect_ex((self.host, porta)) == 0:
            print(f"[+] Porta {porta} aberta")
        sock.close()
            
    def main(self):
        threads = []
        for porta in range(self.porta, self.porta_f):
            t = threading.Thread(target=self.escanea_portas, args=(porta,))
            t.start()
            threads.append(t)
        
        for t in threads:
            t.join()    
            
          
          
          
          
scanner = PortaScanner("localhost", 1, 1024)
scanner.main()'''

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

class PortaScanner:
    def __init__(self, host, start_port, end_port, workers=300, timeout=0.5):
        self.host = host
        self.start_port = start_port
        self.end_port = end_port
        self.workers = workers
        self.timeout = timeout
        self.open_ports = []

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.host, port))
            sock.close()

            if result == 0:
                return port

        except:
            pass

        return None

    def run(self):
        with ThreadPoolExecutor(max_workers=self.workers) as executor:
            futures = {
                executor.submit(self.scan_port, port): port
                for port in range(self.start_port, self.end_port)
            }

            for future in as_completed(futures):
                result = future.result()
                if result:
                    self.open_ports.append(result)

        return sorted(self.open_ports)

  
            
            
            
            
            
        
            
    