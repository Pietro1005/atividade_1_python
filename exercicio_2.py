import random

def gerar_megasena():
    # random.sample(população, quantidade)
    # range(1, 61) gera números de 1 até 60
    numeros = random.sample(range(1, 61), 6)
    
    # Organiza em ordem crescente para facilitar a leitura
    numeros.sort()
    
    print(f"Os números sorteados foram: {numeros}")

if __name__ == "__main__":
    gerar_megasena()