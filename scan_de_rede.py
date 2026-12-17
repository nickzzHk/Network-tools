#!/usr/bin/env python3

import argparse
import time
from scapy.all import Ether, srp, ARP
from colorama import Fore, Style, init

init(autoreset=True)

def scan_rede(ip, mascara):
    inicio = time.time()
    destino = ip + mascara
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(op=1, pdst=destino)
    try:
        enviar, _ = srp(pkt, timeout=5, verbose=False)

        if not enviar:
            print(Fore.RED + "[-] Nenhum dispositivo encontrado na rede, ou IP/mascara")
            return

        print(Fore.GREEN + f"[+] --- IP --- \t\t|\t MAC ---")
        for enviado, recebido in enviar:
            ip_rec = recebido.psrc
            mac_rec = recebido.hwsrc
            print(Fore.GREEN + f"[+] {ip_rec}\t|\t{mac_rec}")

    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n[!] Scan encerrado por (Ctrl+C)")
    except PermissionError:
        print(Fore.RED + "[-] Precisa de permissão para rodar arquivo")
    except Exception as e:
        print(Fore.RED + f"[-] Ocorreu um erro inesperado: {e}")
    finally:
        fim = time.time() - inicio
        print(Style.BRIGHT + f"\n[+] Scan completo em {fim:.2f}s")

def menu():
    p = argparse.ArgumentParser(description="Scan de rede")
    p.add_argument("-i", "--ip", required=True, help="Digite o IP (ex)")
    p.add_argument("-m", "--masc", required=True, help="Digite sua masca")
    args = p.parse_args()

    print(Fore.CYAN + f"[*] Iniciando scan em: {args.ip}{args.masc}")
    scan_rede(args.ip, args.masc)

menu()
