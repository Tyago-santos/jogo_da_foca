NOME_FOCA= "SALVADOR"

jogo_encerrado = False

while jogo_encerrado == False:
    letra_escolhida = input("Digite uma letra encontra palavra certa")

    contador= 0
    lista_contador = []
    while contador < len(NOME_FOCA):
        resultado=None
        
        resultado = NOME_FOCA.find(letra_escolhida)

        if resultado > -1:
            NOME_FOCA = NOME_FOCA.replace(letra_escolhida, "", 1 )
            print(NOME_FOCA)
            lista_contador.append(resultado)
        contador=contador + 1
        jogo_encerrado = True

print(lista_contador)

    # for l in NOME_FOCA:
    #     print(l)
    #     print("_")

