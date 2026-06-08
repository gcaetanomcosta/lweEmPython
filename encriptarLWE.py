import secrets
import numpy as np

def encriptarLWE(A, b, q, mensagemOriginal):
    mensagemOriginalBinario = ''.join(format(byte, '08b') for byte in mensagemOriginal.encode('utf-8'))

    mensagemCifrada = []
    for bit_char in mensagemOriginalBinario:
        bit = int(bit_char)  # transforma '0' ou '1' em inteiro 0 ou 1
    
        # vetor aleatório S
        S = [secrets.randbelow(2) for _ in range(A.shape[0])]
        
        # soma das linhas de A e b indicadas por S
        u = np.zeros(A.shape[1], dtype=int)
        v = 0
        for i in range(A.shape[0]):

            if S[i] == 1:
                u = (u + A[i])
                v = ((v + b[i]))


        #mod q em u # sem erro fresco e sem FOT
        u = u % q
        # adiciona a mensagem (bit) em v e mod q # sem erro fresco e sem FOT
        v = (v + (q//2) * bit) % q

        mensagemCifrada.append((u, v))

    return mensagemCifrada