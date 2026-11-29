# ==============================================================================
# GLOBAL SOLUTION - 2º SEMESTRE DE 2026
# Disciplina: Computational Thinking for Engineering
# Projeto: Simulador de Monitoramento Ambiental para Conforto e Acessibilidade
# ==============================================================================
#
# AMBIENTE ESCOLHIDO: Biblioteca / Sala de Estudos Universitária
# ATIVIDADES: Leitura, estudo individual/em grupo e pesquisas prolongadas.
# NECESSIDADES DOS USUÁRIOS:
# - Pessoas com baixa visão: precisam de iluminação adequada para leitura sem
#   esforço visual excessivo nem ofuscamento.
# - Pessoas com hipersensibilidade auditiva (ex.: TEA) ou usuárias de aparelhos
#   auditivos: necessitam de baixo nível de ruído para manter foco e conforto.
# - Pessoas com mobilidade reduzida ou sensibilidade térmica: dependem de
#   conforto térmico estável durante longos períodos de permanência.
#
# LIMITES DE REFERÊNCIA E FONTES CONSULTADAS:
# 1. Temperatura: 18.0 °C a 25.0 °C
#    Fonte: NR-17 (Ergonomia, item 17.8) - faixa de conforto térmico para
#    ambientes internos climatizados com atividades de esforço intelectual.
# 2. Luminosidade: 500.0 lux a 750.0 lux
#    Fonte: ABNT NBR ISO/CIE 8995-1 - mínimo de 500 lux para áreas de leitura
#    em bibliotecas e teto operacional de 750 lux para evitar ofuscamento.
# 3. Ruído: máximo de 45.0 dB
#    Fonte: ABNT NBR 10152 - referência de conforto acústico para bibliotecas
#    e salas de leitura considerando a margem aceitável da norma.
#
# OBSERVAÇÃO: Os parâmetros abaixo são referências operacionais para fins de
# simulação didática e não substituem uma avaliação técnica ou certificação.
# ==============================================================================

# Parâmetros de referência do ambiente
AMBIENTE = "Biblioteca / Sala de Estudos Universitária"

TEMP_MIN = 18.0   # °C
TEMP_MAX = 25.0   # °C

LUM_MIN = 500.0   # lux
LUM_MAX = 750.0   # lux

RUIDO_MAX = 45.0  # dB


def calcular_estatisticas(valores):
    """
    Calcula média aritmética, maior valor e menor valor de uma lista numérica
    utilizando apenas recursos nativos do Python.
    """
    soma = 0.0
    maior = valores[0]
    menor = valores[0]

    for valor in valores:
        soma += valor
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor

    media = soma / len(valores)
    return media, maior, menor


def ler_inteiro_positivo(mensagem):
    """Solicita um número inteiro maior que zero ao usuário."""
    while True:
        entrada = input(mensagem).strip()
        if entrada.isdigit() and int(entrada) > 0:
            return int(entrada)
        print("Entrada inválida. Informe um número inteiro maior que zero.")


def ler_float(mensagem):
    """Solicita um valor numérico (float) ao usuário, aceitando ponto ou vírgula."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print("Entrada inválida. Digite um valor numérico válido.")


def executar_simulacao():
    """Controla o fluxo principal e permite múltiplas sequências independentes."""
    numero_sequencia = 1

    while True:
        print("\n" + "=" * 65)
        print(f"MONITORAMENTO AMBIENTAL - {AMBIENTE.upper()}")
        print(f"Sequência de análise #{numero_sequencia}")
        print("=" * 65)
        print(
            f"Limites adotados: Temperatura ({TEMP_MIN} a {TEMP_MAX} °C) | "
            f"Luminosidade ({LUM_MIN} a {LUM_MAX} lux) | Ruído (até {RUIDO_MAX} dB)\n"
        )

        # Reinicialização dos dados e contadores para garantir independência
        leituras = []
        alertas_registrados = []

        criticas_temp = 0
        criticas_lum = 0
        criticas_ruido = 0
        leituras_criticas = 0

        qtd_leituras = ler_inteiro_positivo("Quantas leituras deseja registrar? ")

        # Entrada e análise individual de cada leitura
        for i in range(1, qtd_leituras + 1):
            print(f"\n--- Leitura {i} de {qtd_leituras} ---")
            temp = ler_float(f"Leitura {i} - Temperatura ambiente (°C): ")
            lum = ler_float(f"Leitura {i} - Intensidade luminosa (lux): ")
            ruido = ler_float(f"Leitura {i} - Nível de ruído (dB): ")

            # Armazenamento preservando a correspondência dos três parâmetros
            registro = {
                "numero": i,
                "temperatura": temp,
                "luminosidade": lum,
                "ruido": ruido,
            }
            leituras.append(registro)

            # Verificação independente de cada parâmetro
            # (valores exatamente iguais aos limites são considerados válidos)
            alertas_da_leitura = []

            if temp < TEMP_MIN or temp > TEMP_MAX:
                criticas_temp += 1
                alertas_da_leitura.append("Temperatura fora da faixa de conforto definida")

            if lum < LUM_MIN or lum > LUM_MAX:
                criticas_lum += 1
                alertas_da_leitura.append("Iluminação fora da faixa de referência adotada")

            if ruido > RUIDO_MAX:
                criticas_ruido += 1
                alertas_da_leitura.append(
                    "Ruído acima do limite definido. Possível desconforto auditivo"
                )

            if len(alertas_da_leitura) > 0:
                # Contabiliza a leitura crítica apenas uma vez, mesmo com múltiplos alertas
                leituras_criticas += 1
                for alerta in alertas_da_leitura:
                    mensagem_alerta = f"Leitura {i}: {alerta}"
                    print(f"  [ALERTA] {alerta}")
                    alertas_registrados.append(mensagem_alerta)
            else:
                print("  [OK] Leitura dentro dos limites de referência estabelecidos")

        # Separação das listas para aplicação da função estatística
        lista_temp = [item["temperatura"] for item in leituras]
        lista_lum = [item["luminosidade"] for item in leituras]
        lista_ruido = [item["ruido"] for item in leituras]

        media_temp, max_temp, min_temp = calcular_estatisticas(lista_temp)
        media_lum, max_lum, min_lum = calcular_estatisticas(lista_lum)
        media_ruido, max_ruido, min_ruido = calcular_estatisticas(lista_ruido)

        percentual_criticas = (leituras_criticas / qtd_leituras) * 100

        # Classificação geral (exatamente 30% permanece dentro do critério)
        if percentual_criticas > 30.0:
            classificacao = (
                "Estado geral: condições ambientais de atenção, "
                "com frequência de ocorrências acima do critério estabelecido"
            )
        else:
            classificacao = (
                "Estado geral: frequência de ocorrências dentro do "
                "critério estabelecido para a simulação"
            )

        # Montagem do texto do relatório
        linhas_relatorio = [
            "=" * 65,
            "RELATÓRIO DE MONITORAMENTO AMBIENTAL (SIMULAÇÃO)",
            "=" * 65,
            f"Ambiente analisado: {AMBIENTE}",
            f"Quantidade de leituras realizadas: {qtd_leituras}",
            "",
            "LIMITES DE REFERÊNCIA ADOTADOS:",
            f"- Temperatura: {TEMP_MIN:.1f} °C a {TEMP_MAX:.1f} °C (NR-17)",
            f"- Luminosidade: {LUM_MIN:.1f} lux a {LUM_MAX:.1f} lux (ABNT NBR ISO/CIE 8995-1)",
            f"- Ruído: até {RUIDO_MAX:.1f} dB (ABNT NBR 10152)",
            "",
            "ESTATÍSTICAS DO PERÍODO:",
            f"- Temperatura (°C)  -> Média: {media_temp:.2f} | Máximo: {max_temp:.2f} | Mínimo: {min_temp:.2f}",
            f"- Luminosidade (lux)-> Média: {media_lum:.2f} | Máximo: {max_lum:.2f} | Mínimo: {min_lum:.2f}",
            f"- Ruído (dB)*       -> Média: {media_ruido:.2f} | Máximo: {max_ruido:.2f} | Mínimo: {min_ruido:.2f}",
            "  *Nota: A média de ruído representa uma estatística descritiva simplificada",
            "   (média aritmética dos valores informados), não configurando nível sonoro",
            "   equivalente ou avaliação de exposição acústica.",
            "",
            "OCORRÊNCIAS CRÍTICAS:",
            f"- Temperatura fora da faixa: {criticas_temp}",
            f"- Luminosidade fora da faixa: {criticas_lum}",
            f"- Ruído acima do limite: {criticas_ruido}",
            f"- Total de leituras com pelo menos uma condição crítica: {leituras_criticas} de {qtd_leituras}",
            f"- Percentual de leituras críticas: {percentual_criticas:.2f}%",
            "",
            "CLASSIFICAÇÃO GERAL:",
            classificacao,
            "",
            "ALERTAS REGISTRADOS:",
        ]

        if len(alertas_registrados) > 0:
            for alerta in alertas_registrados:
                linhas_relatorio.append(f"- {alerta}")
        else:
            linhas_relatorio.append("- Nenhum alerta registrado. Todas as leituras ficaram dentro dos limites.")

        linhas_relatorio.extend([
            "",
            "OBSERVAÇÃO:",
            "Este resultado refere-se a uma simulação baseada nos critérios operacionais",
            "adotados pelo grupo. Não representa certificação de acessibilidade nem",
            "substitui uma avaliação técnica profissional do espaço.",
            "=" * 65,
        ])

        texto_relatorio = "\n".join(linhas_relatorio)

        # Exibição na tela
        print("\n" + texto_relatorio)

        # Gravação do relatório em arquivo .txt
        nome_arquivo = f"relatorio_monitoramento_{numero_sequencia}.txt"
        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write(texto_relatorio)

        print(f"\nRelatório salvo com sucesso no arquivo: {nome_arquivo}")

        # Continuidade da execução
        while True:
            continuar = input("\nDeseja realizar uma nova sequência de leituras? (S/N): ").strip().upper()
            if continuar in ("S", "N"):
                break
            print("Resposta inválida. Digite 'S' para sim ou 'N' para não.")

        if continuar == "N":
            print("\nExecução encerrada. Obrigado por utilizar o simulador de monitoramento ambiental.")
            break

        numero_sequencia += 1


if __name__ == "__main__":
    executar_simulacao()