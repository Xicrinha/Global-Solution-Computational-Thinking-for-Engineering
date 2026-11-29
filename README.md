# Monitoramento Ambiental para Conforto e Acessibilidade

**Global Solution – 2º Semestre de 2026**  
**Disciplina:** Computational Thinking for Engineering  
**Curso:** Engenharia Mecatrônica – 1º ano (Turma 1EMA)

---

## Integrantes

| Nome Completo | RM |
| César Augusto da Silva Castelo Branco Coelho Filho | RM565273 |
---

## Ambiente Escolhido

**Biblioteca / Sala de Estudos Universitária**

Espaço de uso coletivo destinado à leitura, estudo individual ou em grupo e pesquisas prolongadas. A qualidade ambiental desse local impacta diretamente o conforto e a acessibilidade dos usuários:

* **Pessoas com baixa visão:** precisam de iluminação adequada para leitura sem esforço visual excessivo nem ofuscamento.
* **Pessoas com hipersensibilidade auditiva (ex.: TEA) ou usuárias de aparelhos auditivos:** necessitam de níveis reduzidos de ruído para manter o foco e evitar desconforto sensorial.
* **Pessoas com mobilidade reduzida ou sensibilidade térmica:** dependem de temperatura estável e confortável durante longos períodos de permanência.

---

## Objetivo da Solução

Desenvolver uma aplicação em **Python puro** (sem bibliotecas externas como `math`, `numpy` ou `statistics`) que simule o monitoramento de temperatura, luminosidade e ruído a partir de leituras informadas pelo usuário. O programa valida cada parâmetro de forma independente, emite alertas em caso de desvios, calcula estatísticas descritivas, classifica o estado geral do ambiente e exporta um relatório em arquivo `.txt`, permitindo iniciar novas sequências de análise sem encerrar a execução.

---

## Limites de Referência Adotados

| Parâmetro | Limite Adotado | Unidade | Fonte / Norma | Justificativa |
| :--- | :--- | :--- | :--- | :--- |
| **Temperatura** | 18,0 a 25,0 | °C | NR-17 (item 17.8) | Faixa de conforto térmico para ambientes internos climatizados com atividades de esforço intelectual constante. |
| **Luminosidade** | 500,0 a 750,0 | lux | ABNT NBR ISO/CIE 8995-1 | Mínimo de 500 lux para áreas de leitura em bibliotecas; teto operacional de 750 lux para evitar ofuscamento e desconforto visual. |
| **Ruído** | Máximo de 45,0 | dB | ABNT NBR 10152 | Referência de conforto acústico para bibliotecas e salas de leitura considerando a margem de tolerância da norma. |

> **Observação:** Valores exatamente iguais aos limites são considerados dentro da faixa estabelecida. A média de ruído exibida pelo programa é uma estatística descritiva simplificada (média aritmética), não configurando nível sonoro equivalente ou avaliação de exposição acústica.

---

## Critério de Classificação Geral

* **Até 30% de leituras críticas (inclusive):** *"Estado geral: frequência de ocorrências dentro do critério estabelecido para a simulação"*.
* **Mais de 30% de leituras críticas:** *"Estado geral: condições ambientais de atenção, com frequência de ocorrências acima do critério estabelecido"*.

Uma leitura com mais de um parâmetro fora dos limites gera múltiplos alertas, mas é contabilizada apenas uma vez no cálculo do percentual de leituras críticas.

---

## Estrutura do Repositório

```text
├── monitoramento_ambiental.py       # Código-fonte principal em Python
├── relatorio_monitoramento_1.txt    # Exemplo de relatório gerado pelo programa
└── README.md                        # Documentação do projeto
