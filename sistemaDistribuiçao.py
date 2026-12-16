import requests

from rich import print

from funcoes import cabeçalho, menu

requests.post("http://127.0.0.1:8000/tabela_de_distribuicao/")

requests.post("http://127.0.0.1:8000/tabela_de_pedidos/")

while True:


    (cabeçalho("SISTEMA DE DISTRIBUIÇÃO DE MATERIAL"))


    (menu("[1] - DISTRIBUIR MATERIAL  [2] - VISUALIZAR MATERIAL   [3] - FAZER PEDIDO DE MATERIAL   [4] - ENCERRAR E FECHAR O SISTEMA" )) 
    while True:
        try:
            opcao = int(input("Qual opção deseja?"))
        except ValueError:
            print("[red]Digite um número inteiro para selecionar uma opção[/]")
        

       
            if opcao == 1:
                    opcao1 = int(input("Quantos equipamentos voce quer retirar?"))

                    opcao2 = int(input("Qual é o id do equipamento que deseja retirar?"))
        except ValueError:
                print("[red]Digite a quantidade e o id em números inteiros para enviar os dados.[/]")
        else:
                    resposta = requests.put(
                        
                        f"http://127.0.0.1:8000/material_distribuicao/{opcao2}",
                        json = {"quantidade": opcao1 }
                                        
                                                
                                        
                                        )
                    if resposta.status_code == 200:
                        print("[green]Operação realizada[/]")
        break
            
    if opcao == 2:
        while True:
            try:
                resposta1 = requests.get(

                    "http://127.0.0.1:8000/visualizar_material/")
                if resposta1.status_code == 200:
                    print(resposta1.json())

            except resposta1.status_code == 404:
                print("[red]Nenhum material cadastrado[/]")
            else:
                break

    if opcao == 3:
        while True:
            try:
                pedido = str(input("Qual é o nome do material?"))

                pedido1 = str(input("Que tipo é esse material?"))

                pedido2 = int(input("Quantidade do material:"))
            except ValueError:
                print("[red]Digite o valor correto para enviar![/]")
            else:
                break



        resposta2 = requests.post(

                "http://127.0.0.1:8000/pedidos/",
                json = {"nome_do_material": pedido, "tipo_do_material": pedido1, "quantidade_do_material":pedido2}

        )
        if resposta2.status_code == 404:
            print("[red]Erro ao enviar o pedido[/]")
        if resposta2.status_code == 200:
            print("[green]Pedido feito com sucesso![/]")

    if opcao == 4:
         break