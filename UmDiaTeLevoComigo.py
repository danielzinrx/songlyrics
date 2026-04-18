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
    time.sleep(0.6)


def sing():
    clear()

    write("Sofro e morro todo dia", 0.08, "yellow")
    write("Vivendo essa agonia que me tira a paz", 0.07)

    console.print()
    time.sleep(1.2)

    write("Um dia te levo comigo", 0.09, "yellow")
    write("E, de saudade suas, eu não choro mais", 0.07)

    console.print()
    time.sleep(1.4)

    write("Quem tem amor assim distante", 0.08, "yellow")
    write("Não tem o bastante pra sobreviver", 0.07)

    console.print()
    time.sleep(1.5)

    write("Pra todo mal na minha vida,", 0.08, "yellow")
    write("pra curar qualquer ferida", 0.07)

    console.print()
    time.sleep(0.8)

    write("Meu remédio é você", 0.1, "yellow")

    console.print()
    time.sleep(1.5)

    write("Pra todo mal na minha vida,", 0.08)
    write("pra curar qualquer ferida", 0.07)

    console.print()
    time.sleep(0.8)

    write("Meu remédio é você", 0.1, "yellow")

    time.sleep(2)

    clear()


sing()