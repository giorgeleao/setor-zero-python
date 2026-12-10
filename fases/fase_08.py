# -*- coding: utf-8 -*-
"""Fase 08 - Repetições Contadas (for e range)."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa um laço for com range(1, 5) para repetir o comando."
    linhas = [x.strip() for x in saida.splitlines() if x.strip()]
    if linhas != ["TORRE 1", "TORRE 2", "TORRE 3", "TORRE 4"]:
        return "A saída deve mostrar TORRE 1, TORRE 2, TORRE 3 e TORRE 4, uma por linha."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa um laço for com range(5) para acumular a energia."
    if env.get("acumulado") != 50:
        return "Soma 10 cinco vezes na variável acumulado até chegar a 50."
    if saida.strip() != "50":
        return "Exibe o valor final de acumulado após o laço: print(acumulado)."
    return None


FASE = {
    "numero": 8,
    "titulo": "Ciclos de Automação",
    "boas_vindas_aria": "Em vez de repetir linhas iguais, vamos usar o laço for para automatizar tarefas.",
    "missoes": [
        {
            "titulo": "Ativação em Série",
            "objetivo": 'Usa for n in range(1, 5): para exibir "TORRE" seguido do número n (de 1 até 4).',
            "secoes": [
                {
                    "titulo": "Laço for e range()",
                    "paragrafos": [
                        "for (para cada) repete um bloco de código várias vezes.",
                        "range(1, 5) gera os números 1, 2, 3 e 4 (o último número não entra).",
                    ],
                    "exemplo": 'for i in range(1, 4):\n    print("SETOR", i)',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Quatro torres sincronizadas em série! Energia atual: {energia}.",
            "dicas": [
                "Escreve for n in range(1, 5): na primeira linha.",
                'Na segunda linha (com 4 espaços), escreve print("TORRE", n).',
                "Lembra que range(1, 5) para no 4.",
            ],
        },
        {
            "titulo": "Coleta Contínua",
            "objetivo": "Com acumulado = 0, usa for _ in range(5): para somar 10 em acumulado a cada volta e exibe acumulado no final.",
            "secoes": [
                {
                    "titulo": "Acumulador dentro do laço",
                    "paragrafos": [
                        "Tudo que está recuado dentro do for repete a cada volta.",
                        "O que fica sem recuo depois do for roda apenas uma vez no final.",
                    ],
                    "exemplo": "total = 0\nfor passo in range(3):\n    total += 5\nprint(total)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "acumulado": 0},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Coleta automatizada concluída! Energia atual: {energia}.",
            "dicas": [
                "Usa for i in range(5): (podes chamar a variável de i ou passo).",
                "Dentro do laço (4 espaços), escreve acumulado += 10.",
                "Fora do laço (sem espaços à esquerda), escreve print(acumulado).",
            ],
        },
    ],
}