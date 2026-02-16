import dns.resolver
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

class ReconSubdomains:

    def __init__(self, domain, wordlist, threads, stealth, output):
        self.domain = domain
        self.wordlist = Path(wordlist)
        self.threads = threads
        self.output = output

        self.resolver = dns.resolver.Resolver()

        # escolher DNS
        if stealth:
            try:
                self.resolver.nameservers = ['127.0.0.1']
                self.resolver.port = 9053
                self.resolver.resolve("google.com", "A", lifetime=1)
                print("[+] Modo STEALTH (Tor DNS)")
            except:
                print("[!] Tor não encontrado, usando DNS normal")
                self.set_fast_dns()
        else:
            self.set_fast_dns()

        self.resolver.timeout = 2
        self.resolver.lifetime = 2

    def set_fast_dns(self):
        self.resolver.nameservers = ["1.1.1.1"]
        self.resolver.port = 53
        print("[+] Modo FAST (1.1.1.1)")

    # -------------------------------------

    def check_sub(self, sub):
        sub = sub.strip()
        url = f"{sub}.{self.domain}"

        try:
            cname = self.resolver.resolve(url, "CNAME")
            for r in cname:
                result = f"{url} -> {r.target}"
                print(result)
                return result
        except:
            return None

    # -------------------------------------

    def run(self):
        with open(self.wordlist) as f:
            subs = f.readlines()

        resultados = []

        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            for r in executor.map(self.check_sub, subs):
                if r:
                    resultados.append(r)

        if self.output:
            with open(self.output, "w") as f:
                for r in resultados:
                    f.write(r + "\n")

        print(f"\n[+] Encontrados: {len(resultados)}")
        return resultados


# =====================================================

def banner():
    print("""
  ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗
  ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║
  ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║
  ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║
  ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║
  ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝
        Subdomain Recon Tool
    """)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("domain")
    parser.add_argument("wordlist")
    parser.add_argument("-t", "--threads", type=int, default=30)
    parser.add_argument("-o", "--output")
    parser.add_argument("--stealth", action="store_true")

    args = parser.parse_args()

    banner()

    tool = ReconSubdomains(
        args.domain,
        args.wordlist,
        args.threads,
        args.stealth,
        args.output
    )

    tool.run()


if __name__ == "__main__":
    main()
