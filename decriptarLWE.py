import numpy as np

def decriptarLWE(q, s, mensagemCifrada):

    mensagemDecifrada = []
    for bitCifrado in mensagemCifrada:
        decifrador = (bitCifrado[1] - (bitCifrado[0] @ s)) % q

        # mais próximo de q//2 ou de 0?
        if decifrador < q//4 or decifrador > 3*q//4:
            bitDecifrado = 0
        else:
            bitDecifrado = 1

        mensagemDecifrada.append(bitDecifrado)

    # binario para utf-8
    mensagemDecifrada = "".join(str(b) for b in mensagemDecifrada)
    bytes_lista = [int(mensagemDecifrada[i:i+8], 2) for i in range(0, len(mensagemDecifrada), 8)]
    mensagem_bytes = bytes(bytes_lista)
    mensagemOriginalReformatada = mensagem_bytes.decode('utf-8')

    return mensagemOriginalReformatada
