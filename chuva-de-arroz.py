import time
import os
from rich.console import Console
from rich.live import Live

console = Console()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

clear()

def write(text, speed, cor="white"):
    linha = ""

    with Live("", console=console, refresh_per_second=20, transient=True) as live:
        for letra in text:
            linha += letra
            live.update(f"[{cor}]{linha}[/]")
            time.sleep(speed)

    console.print(f"[bold {cor}]{text}[/]")
    time.sleep(0.4)

def sing():
    clear()
    
    write("Não mudei de cidade nem de telefone, só escolhi ser feliz", 0.12)
    time.sleep(0.3)
    write("É o mesmo endereço, o mesmo apartamento em frente à igreja matriz", 0.10)
    time.sleep(0.7)
    
    write("Por isso todo mundo passa e, quem nunca passou, vai passar", 0.08)
    time.sleep(0.7)
    write("Já tô dizendo aos meus amigos: Calma, que eu não vou pirar", 0.08)
    time.sleep(0.8)
    console.print()

    write("Já pirei", 0.12, "magenta")
    write("Me apaixonei", 0.15, "magenta")
    time.sleep(0.7)
    write("Perdidamente", 0.14, "magenta")
    time.sleep(0.9)
    
    write("E o que eu sei", 0.1)
    time.sleep(0.3)
    write("É que daqui pra frente", 0.09)
    time.sleep(1.1)
    console.print()

    write("Vai ser nossa cidade, nosso telefone", 0.1, "magenta")
    write("Nosso endereço, nosso apartamento", 0.1, "magenta")
    write("Sabe aquela igreja? Tô aqui na frente", 0.09, "magenta")
    write("Imaginando chuva de arroz na gente...", 0.09, "cyan")
    
    time.sleep(3)
    clear()

sing()