temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]

maior_criticos = -1
sala_maior_risco = 0

for i, sala in enumerate(temperaturas):
    num_sala = i + 1
    media = sum(sala) / len(sala)

    # Conta quantas temperaturas são >= 33
    criticos = 0
    for t in sala:
        if t >= 33:
            criticos += 1

    print(f"Sala {num_sala}")
    print(f"Média: {media}")
    print(f"Registros críticos: {criticos}")
    print("-" * 10)

    # Verifica qual sala tem mais registros críticos
    if criticos > maior_criticos:
        maior_criticos = criticos
        sala_maior_risco = num_sala

print(f"Sala com maior risco: Sala {sala_maior_risco}")