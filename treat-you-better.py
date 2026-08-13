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
    
    write("'Cause I know I can Treat", 0.09)
    write("you better", 0.18)
    time.sleep(0.2)
    write("Than he can", 0.08)
    console.print()
    write("And any girl like you", 0.06)
    time.sleep(0.1)
    write("deserves a", 0.18)
    console.print()
    write("gentleman", 0.15, "magenta")
    time.sleep(0.1)
    write("Tell me why are we", 0.05)
    write("Wasting time, on all your", 0.05)
    write("Wasted crying, when you", 0.03)
    write("Should be with me instead", 0.03)
    time.sleep(1.1)
    console.print()

    write("Vai ser nossa cidade, nosso telefone", 0.1, "magenta")
    write("Nosso endereço, nosso apartamento", 0.1, "magenta")
    write("Sabe aquela igreja? Tô aqui na frente", 0.09, "magenta")
    write("Imaginando chuva de arroz na gente...", 0.09, "cyan")
    
    time.sleep(3)
    clear()

sing()