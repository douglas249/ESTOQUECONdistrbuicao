import requests
from funcoes import cabeçalho, menu

requests.post("http://127.0.0.1:8000/tabela_de_distribuicao/")

requests.post("http://127.0.0.1:8000/tabela_de_pedidos/")

while True:


    (cabeçalho("SISTEMA DE DISTRIBUIÇÃO DE MATERIAL"))


    (menu("[1] - DISTRIBUIR MATERIAL  [2] - VISUALIZAR MATERIAL   [3] - FAZER PEDIDO DE MATERIAL")) 

    opcao = int(input("Qual opção deseja?"))

    if opcao == 1:
        opcao1 = int(input("Quantos equipamentos voce quer retirar?"))

        opcao2 = int(input("Qual é o id do equipamento que deseja retirar?"))

        resposta = requests.put(
            
            f"http://127.0.0.1:8000/material_distribuicao/{opcao2}",
            json = {"quantidade": opcao1 }
                                
                                        
                                
                                )
        
    elif opcao == 2:

        resposta1 = requests.get(

            "http://127.0.0.1:8000/visualizar_material/"


        )
        print(resposta1.json())


    elif opcao == 3:

        pedido = str(input("Qual é o nome do material?"))

        pedido1 = str(input("Que tipo é esse material?"))

        pedido2 = int(input("Quantidade do material:"))



        resposta2 = requests.post(

                "http://127.0.0.1:8000/pedidos/",
                json = {"nome_do_material": pedido, "tipo_do_material": pedido1, "quantidade_do_material":pedido2}



        )