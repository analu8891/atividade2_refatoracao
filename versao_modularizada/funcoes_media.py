def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3
def verificar_situacao(media):
    if media >= 6.5:
           return "Aprovado."
    elif media >= 5:
        return "Recuperação."
    else:
        return "Reprovado."