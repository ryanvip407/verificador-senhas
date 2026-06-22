import re

def verificar_senha(senha):
    pontos = 0
    feedback = []

    if len(senha) >= 8:
        pontos += 1
    else:
        feedback.append("Mínimo 8 caracteres")

    if re.search(r"[A-Z]", senha):
        pontos += 1
    else:
        feedback.append("Adicione letras maiúsculas")

    if re.search(r"[a-z]", senha):
        pontos += 1
    else:
        feedback.append("Adicione letras minúsculas")

    if re.search(r"\d", senha):
        pontos += 1
    else:
        feedback.append("Adicione números")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha):
        pontos += 1
    else:
        feedback.append("Adicione caracteres especiais (!@#...)")

    if pontos <= 2:
        nivel = "FRACA"
    elif pontos <= 3:
        nivel = "MEDIA"
    else:
        nivel = "FORTE"

    print(f"\nSenha digitada: {'*' * len(senha)}")
    print(f"Nível: {nivel} ({pontos}/5 critérios atendidos)")
    if feedback:
        print("Como melhorar:")
        for f in feedback:
            print(f"  - {f}")
    print("-" * 40)

while True:
    senha = input("\nDigite uma senha para analisar (ou 'sair' para encerrar): ")
    if senha.lower() == "sair":
        break
    verificar_senha(senha)