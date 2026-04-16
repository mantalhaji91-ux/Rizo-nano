import os
import socket
import requests
import platform
import time

def main():
    os.system('clear')
    
    # 7 Colors for Rainbow Effect
    R = "\033[91m" # Red
    G = "\033[92m" # Green
    Y = "\033[93m" # Yellow
    B = "\033[94m" # Blue
    P = "\033[95m" # Purple
    C = "\033[96m" # Cyan
    W = "\033[97m" # White
    RESET = "\033[0m"

    # Stylish Rainbow ASCII Art Banner
    print(f"{R} ██████╗ {G}██╗{Y}███████╗ {B}██████╗     {P}██╗  ██╗ {C}█████╗  {W}██████╗██╗  ██╗███████╗██████╗ ")
    print(f"{R} ██╔══██╗{G}██║{Y}╚══███╔╝{B}██╔═══██╗    {P}██║  ██║{C}██╔══██╗{W}██╔════╝██║ ██╔╝██╔════╝██╔══██╗")
    print(f"{R} ██████╔╝{G}██║{Y}  ███╔╝ {B}██║   ██║    {P}███████║{C}███████║{W}██║     █████╔╝ █████╗  ██████╔╝")
    print(f"{R} ██╔══██╗{G}██║{Y} ███╔╝  {B}██║   ██║    {P}██╔══██║{C}██╔══██║{W}██║     ██╔═██╗ ██╔══╝  ██╔══██╗")
    print(f"{R} ██║  ██║{G}██║{Y}███████╗{B}╚██████╔╝    {P}██║  ██║{C}██║  ██║{W}╚██████╗██║  ██╗███████╗██║  ██╗")
    print(f"{R} ╚═╝  ╚═╝{G}╚═╝{Y}╚══════╝ {B}╚═════╝     {P}╚═╝  ╚═╝{C}╚═╝  ╚═╝ {W}╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝")
    
    print(f"{Y}           [ Created by: Rizo Hacker | Version: 3.0 ]{RESET}")
    print(f"{W}=" * 75 + f"{RESET}")
    
    access = input(f"\n{C}Enter Access Key: {RESET}")
    
    if access == "zaynilegend":
        while True:
            os.system('clear')
            print(f"{G}--- RIZO HACKER CONTROL PANEL (ACTIVE) ---{RESET}")
            print(f"\n{C}1. Scan My IP")
            print("2. Website IP Finder")
            print("3. Termux Optimizer")
            print("4. About Developer")
            print("5. System Info")
            print("0. Exit")
            print("-" * 45 + f"{RESET}")

            choice = input("\nSelect Option: ")

            if choice == "1":
                try:
                    data = requests.get('https://ipapi.co/json/').json()
                    print(f"\n{G}[*] IP: {data.get('ip')}\n[*] City: {data.get('city')}\n[*] ISP: {data.get('org')}{RESET}")
                except: print(f"{R}[!] Error.{RESET}")
                input("\nPress Enter to return...")

            elif choice == "2":
                host = input("\nEnter Website URL: ")
                try:
                    ip = socket.gethostbyname(host)
                    print(f"\n{G}[+] {host} -> {ip}{RESET}")
                except: print(f"{R}[!] Invalid URL.{RESET}")
                input("\nPress Enter to return...")

            elif choice == "3":
                print(f"\n{Y}[*] Cleaning Junk Files...{RESET}")
                os.system("apt autoremove -y && apt clean")
                time.sleep(2)
                print(f"{G}[+] Done!{RESET}")
                input("\nPress Enter to return...")

            elif choice == "4":
                print(f"\n{C}Name: Rizo Hacker | Status: Legend{RESET}")
                print(f"{C}GitHub: github.com/mantalhaji91-ux{RESET}")
                input("\nPress Enter to return...")

            elif choice == "5":
                print(f"\n{C}OS: {platform.system()}\nNode: {platform.node()}\nArch: {platform.machine()}{RESET}")
                input("\nPress Enter to return...")

            elif choice == "0":
                print(f"{Y}Exiting... Allah Hafiz!{RESET}")
                break
    else:
        print(f"\n{R}[!] Access Denied! Wrong Key.{RESET}")

if __name__ == "__main__":
    main()

