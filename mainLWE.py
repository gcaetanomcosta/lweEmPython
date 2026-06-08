import numpy as np
from LWE import LWE
from encriptarLWE import encriptarLWE
from decriptarLWE import decriptarLWE

def mainLWE():
    q = 257 #módulo
    n = 16 #Dimensões de s
    m = 64 #Numero de linhas de A, no paper regev usou 5n como m, mas não precisa ser 5n, preferi usar 4n por ser potencia de 2.
    eta = 3 #erro máximo, Regev utiliza distribuição gaussiana discreta periódica para o erro, mas por não ser possível um erro máximo, utilizarei CBD assim como outras implementações existentes.

    instanciaLWE = LWE(q, n, m, eta)
    #fazer a inicialização e serializacao disso em um gerarLWE. aqui apenas abrir a instancia gerada

    mensagemOriginal = 'Olá Mundo!Olá Mundo!Olá Mundo!Olá Mundo!Olá Mundo!'

    mensagemCifrada = encriptarLWE(instanciaLWE.A, instanciaLWE.b, instanciaLWE.q, mensagemOriginal)
    mensagemDecifrada = decriptarLWE(instanciaLWE.q, instanciaLWE.s, mensagemCifrada)

    print("Mensagem Original:", mensagemOriginal)
    print('Mensagem Decifrada:', mensagemDecifrada)

    #A, b, q, s, mensagemCifrada



if __name__ == "__main__":
    mainLWE()