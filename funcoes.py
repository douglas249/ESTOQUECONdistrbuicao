from rich import print
from rich.panel import Panel
import tabulate

def cabeçalho(titulo):
    """funcao para exibir um cabeçaljo"""

    print('-' * 90)

    print(f'[blue]{titulo}[/]'.center(90))

    print('-' * 90)
    


#fiz um  menu de seleção para o usuario escolher#
def menu(msg):
    """funcao para exibir um menu de seleção ou qual quer outra menssagem passada no parametro"""

    print('-' * 90)

    print(f'[green]{msg}[/]'.center(90))

    return msg