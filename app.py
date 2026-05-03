from colorama import Fore, Style, init

init(autoreset=True)

niveis = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]

def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE
      
def monitorar():
    print("=== MONITORAMENTO DO RESERVATÓRIO ===\n")

    for i in range(len(niveis)):
        nivel = i + 1
        mensagem = niveis[i]
        cor = definir_cor(nivel)

        print(f"{cor}Nível {nivel}: {mensagem}{Style.RESET_ALL}")

monitorar()