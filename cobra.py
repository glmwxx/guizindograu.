INGRESSOS_MAXIMOS = 100
LIMITE_CONVITES_EXTRAS = 20

num_estudantes = int(input("Quantos estudantes vão participar? "))
num_instrutores = int(input("Quantos instrutores? "))
num_extras = int(input("E quantos convidados extras? "))

total_participantes = num_estudantes + num_instrutores + num_extras

if num_extras > LIMITE_CONVITES_EXTRAS:
    print("Oops! O número de convidados extras ultrapassou o limite de 20.")
elif total_participantes > INGRESSOS_MAXIMOS:
    print("Infelizmente, a capacidade máxima foi atingida. O número total de participantes é maior que 100.")
else:
    print("Ótimo! O evento pode ser realizado.")
    print(f"O total de pessoas presentes será de {total_participantes}.")
    print(f"Restarão {INGRESSOS_MAXIMOS - total_participantes} ingressos.")