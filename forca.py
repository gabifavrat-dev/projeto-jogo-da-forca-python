import random

palavras = ["python", "tecnologia", "programacao", "desenvolvedor", "algoritmo"]

def jogar():
    palavra_secreta = random.choice(palavras)
    letras_descobertas = ["_"] * len(palavra_secreta)
    tentativas = 6
    letras_erradas = []

    print("🎮 Bem-vindo ao Jogo da Forca!")

    while tentativas > 0 and "_" in letras_descobertas:
        print("\nPalavra:", " ".join(letras_descobertas))
        print("Tentativas restantes:", tentativas)
        print("Letras erradas:", ", ".join(letras_erradas))

        letra = input("Digite uma letra: ").lower()

        if letra in palavra_secreta:
            for i in range(len(palavra_secreta)):
                if palavra_secreta[i] == letra:
                    letras_descobertas[i] = letra
        else:
            if letra not in letras_erradas:
                letras_erradas.append(letra)
                tentativas -= 1
            else:
                print("Você já tentou essa letra!")

    if "_" not in letras_descobertas:
        print("\n🎉 Parabéns! Você venceu!")
    else:
        print("\n💀 Você perdeu! A palavra era:", palavra_secreta)

jogar()
