import secrets
import numpy as np

class LWE:
    def __init__(self, q, n, m, eta):
        """Gera e armazena uma instância LWE"""
        
        self.q = q
        self.n = n
        self.m = m
        self.eta = eta
        
        self.s = np.array([secrets.randbelow(q) for _ in range(n)])
        self.A = np.array([[secrets.randbelow(q) for _ in range(n)] for _ in range(m)])
        self.e = np.array([
            (sum(secrets.randbelow(2) for _ in range(eta)) - 
             sum(secrets.randbelow(2) for _ in range(eta)))
            for _ in range(m)
        ])
        
        self.b = (self.A @ self.s + self.e) % q

        #ataque de canal lateral


if __name__ == "__main__":
    q = 257
    n = 16
    m = 64
    e = 2

    #gerarLWE(q, n, m, e)
    LWE(q, n, m, e)