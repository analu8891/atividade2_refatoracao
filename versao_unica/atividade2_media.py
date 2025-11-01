
def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def verificar_situacao(media):
    if media >= 6.5:
        return "Aprovado."
    elif media >= 5:
        return "Recuperação."
    else:
        return "Reprovado."
    

def main():
    print("Programa que verifica a média do aluno.")
    nome = input("Nome do aluno: ")


    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    media = calcular_media(nota1, nota2, nota3)
    print(f"A média do aluno {nome} é {media:.2f}")


    situacao = verificar_situacao(media)
    print(situacao)


    if __name__ == "__main__":
        main()