import sys


def carregar_entrada(arq_entrada):
    with open(arq_entrada, "r", encoding="utf-8") as arq:
        unidades_tempo = int(arq.readline())
        numero_clientes = int(arq.readline())
        fatores = [float(valor) for valor in arq.read().split()]

    if unidades_tempo < 0 or numero_clientes < 0:
        raise ValueError("O tempo e o número de clientes não podem ser negativos.")

    if len(fatores) != numero_clientes:
        raise ValueError("Informe um fator para cada cliente.")

    for fator in fatores:
        if not -0.5 <= fator <= 0.5:
            raise ValueError("Os fatores devem estar entre -0.5 e 0.5.")

    return unidades_tempo, numero_clientes, fatores


def simular(unidades_tempo, numero_clientes, fatores):
    relogios = [0.0] * (numero_clientes + 1)

    with open("log_berkeley.txt", "w", encoding="utf-8") as log:
        for unidade_tempo in range(1, unidades_tempo + 1):
            relogios[0] += 1

            for i in range(numero_clientes):
                relogios[i + 1] += 1 + fatores[i]

            if unidade_tempo % 5 == 0:
                media = sum(relogios) / len(relogios)
                for i in range(len(relogios)):
                    relogios[i] = media

            linha = " ".join(f"{relogio:.2f}" for relogio in relogios)
            log.write(linha + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python codigo_base.py [arquivo de entrada]")
        sys.exit(1)

    arq_entrada = sys.argv[1]

    try:
        unidades_tempo, numero_clientes, fatores = carregar_entrada(arq_entrada)
        simular(unidades_tempo, numero_clientes, fatores)
    except (OSError, ValueError) as erro:
        print(f"Erro: {erro}")
        sys.exit(1)

    print("Simulação concluída. Resultado salvo em log_berkeley.txt.")
