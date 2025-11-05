# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.

aluno = input("digite seu nome : ")
n1 = float(input("digite a primeira nota : " ))
n2 = float(input("digite a segunda nota : " ))
n3 = float(input("digite a terceira nota : " ))

media = (n1+n2+n3) / 3

if media >=7 :
    print(f"aprovado, sua média {media:.2f} , parabéns {aluno} ")

elif media <=6.9 and media >=5.0 :
    print(f"recuperação , {aluno} , sua média foi {media:.2f} ")

else :
    print(f"reprovado , {aluno}  , sua média foi {media:.2f} " )