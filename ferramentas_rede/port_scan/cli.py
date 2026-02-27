import argparse
import json
from scan_portas import PortaScanner
from banner import grab_banner
from  pathlib import Path

def caminho_arquivo(nome_arquivo):
    return Path(__file__).parent.resolve() / nome_arquivo

def main():
    
    parser = argparse.ArgumentParser(description="PyPortScanner - Advanced Port Scanner")
    parser.add_argument("--host", required=True, help="Target host")
    parser.add_argument("--ports", required=True, help="Port range (ex: 1-1000)")
    parser.add_argument("--workers", type=int, default=300)
    parser.add_argument("--output", help="Save output to JSON file")

    args = parser.parse_args()

    start, end = map(int, args.ports.split("-"))

    scanner = PortaScanner(args.host, start, end, workers=args.workers)
    open_ports = scanner.run()

    results = []

    for port in open_ports:
        banner = grab_banner(args.host, port)
        result = {
            "port": port,
            "banner": banner
        }
        results.append(result)
        print(f"[+] {port} OPEN")
        if banner:
            print(f"    ↳ {banner}")

    caminho = caminho_arquivo(args.output)
    if args.output:
        with open(caminho, "w") as f:
            json.dump(results, f, indent=4)

if __name__ == "__main__":
    main()
