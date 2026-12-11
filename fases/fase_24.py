# -*- coding: utf-8 -*-
"""Fase 24: Contagem Regressiva e Controle de Ciclos — Capítulo 24 da reconstrução."""
import ast


def _tem_laco(arvore):
    return any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_laco(arvore):
        return "Use um laço ('while' ou 'for') para executar a contagem regressiva."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas durante a contagem para acompanhar os passos."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_laco(arvore):
        return "Use um laço ('while' ou 'for') para controlar as rodadas do ciclo."
    if not saida.strip():
        return "Exiba mensagens ou contadores do ciclo no terminal usando print(...)."
    return None


FASE = {
    "numero": 24,
    "titulo": "Contagem Regressiva e Controle de Ciclos",
    "boas_vindas_aria": (
        "Capítulo 24 — Preparando a Ignição: Antes de ativar grandes sistemas "
        "da cidade, precisamos de contagens regressivas e ciclos bem controlados "
        "para que tudo entre em sincronia!"
    ),
    "regras_ast": [
        ["Laço for ou while", "Use um laço de repetição para conduzir os passos do ciclo."],
        ["Condição ou intervalo claro", "Garanta que o ciclo avance e termine sem travar."],
        ["Mensagens livres", "Crie suas próprias falas de contagem e ativação."],
    ],
    "missoes": [
        {
            "titulo": "Contagem Regressiva da Turbina",
            "objetivo": "Use 'while' ou 'for' para fazer uma contagem regressiva e exibir os passos com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 125,
            "sucesso": (
                "Contagem concluída! A turbina entrou no ciclo programado com "
                "segurança. Energia atual: {energia}."
            ),
            "dicas": [
                'Com while: comece com contagem = 3, use while contagem > 0:, exiba e faça contagem -= 1.',
                "Com for: você também pode usar range(3, 0, -1) para contar de 3 até 1.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Sequência de Partida",
                    "paragrafos": [
                        "A turbina principal exige uma contagem regressiva antes de abrir o fluxo de energia.",
                        "ARIA acompanha: 'Em contagem regressiva, o valor diminui até chegar ao ponto de parada.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'tempo = 3\nwhile tempo > 0:\n    print(f"Faltam {tempo}")\n    tempo -= 1',
                },
            ],
        },
        {
            "titulo": "Ciclo de Tentativas de Sincronia",
            "objetivo": "Use 'while' ou 'for' para simular tentativas de sincronia e exiba o resultado no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 130,
            "sucesso": (
                "Sincronia estabelecida! Os ciclos rodaram de forma previsível e "
                "limpa. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie tentativa = 1 e use while tentativa <= 3: exibindo o progresso e somando tentativa += 1.',
                "Você pode encerrar com uma mensagem final fora do laço.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Alinhando os Relógios da Rede",
                    "paragrafos": [
                        "Os relógios internos dos setores precisam alinhar seus pulsos antes de encerrar o turno.",
                        "ARIA diz: 'Controlar o número de ciclos evita repetições desnecessárias.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'ciclo = 1\nwhile ciclo <= 2:\n    print(f"Alinhando pulso {ciclo}")\n    ciclo += 1\nprint("Relógios alinhados")',
                },
            ],
        },
    ],
}