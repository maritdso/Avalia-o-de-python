turma = []

num_alunos = int(input("Quantos alunos deseja cadastrar? "))

for i in range(num_alunos):
    print(f"\nCadastro do aluno {i+1}")
    
    # Garantir que o nome não tenha números
    while True:
        try:
            nome = input("Nome do aluno: ")
            if any(char.isdigit() for char in nome):  # Verifica se há números no nome
                raise ValueError("Nome não pode conter números.")
            break
        except ValueError as e:
            print(e)
    
    # Cadastro das notas
    notas = []
    for j in range(1, 4):
        while True:
            try:
                nota = float(input(f"Nota {j} (0 a 10): "))
                if 0 <= nota <= 10:
                    notas.append(nota)
                    break
                else:
                    print("A nota deve estar entre 0 e 10.")
            except ValueError:
                print("Digite um número válido para a nota.")
    
    media = sum(notas) / 3
    
    if media >= 7.0:
        situacao = "Aprovado"
    elif media >= 5.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
    
    turma.append([nome, notas, media, situacao])

print("\nBoletim da Turma:")
for aluno in turma:
    nome, notas, media, situacao = aluno
    notas_str = ", ".join(f"{n:.1f}" for n in notas)
    print(f"Aluno: {nome}\nNotas: {notas_str}\nMédia: {media:.2f}\nSituação: {situacao}\n")
