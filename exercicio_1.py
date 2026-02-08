import random

def jogar_jokenpo():
    opcoes = ["Pedra", "Papel", "Tesoura"]
    
    # Jogada do Computador
    computador = random.choice(opcoes)
    
    # Jogada do Usuário
    print("Suas opções: [0] Pedra, [1] Papel, [2] Tesoura")
    try:
        escolha_usuario = int(input("Digite o número da sua jogada: "))
        usuario = opcoes[escolha_usuario]
    except (ValueError, IndexError):
        print("Opção inválida! Tente novamente.")
        return

    print(f"\nVocê: {usuario}")
    print(f"Computador: {computador}\n")

    # Lógica para determinar o vencedor
    if usuario == computador:
        print("Empate!")
    elif (usuario == "Pedra" and computador == "Tesoura") or \
         (usuario == "Papel" and computador == "Pedra") or \
         (usuario == "Tesoura" and computador == "Papel"):
        print("Você venceu! 🎉")
    else:
        print("O computador venceu! 🤖")

# Executa o jogo
if __name__ == "__main__":
    jogar_jokenpo()