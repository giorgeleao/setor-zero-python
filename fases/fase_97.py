# -*- coding: utf-8 -*-
"""Fase 97 — Cidade 02: Malha Conectada | Conceito: calcular diferença entre dois valores."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    dif = env.get("diferenca_sinal")
    if tem_sub and tem_if and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif > 0:
        return None
    if not (tem_sub and tem_if):
        return "Use if e subtração (-) para calcular diferenca_sinal de forma positiva."
    return "A variável diferenca_sinal deve ser maior que 0."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 97,
    "titulo": "Diferença Positiva Entre Leituras",
    "conceito_logica": "Cálculo de diferença entre grandezas usando if e subtração (-)",
    "boas_vindas_aria": "Na Fase 97 você compara duas leituras e calcula a diferença positiva entre elas.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_sinal > 0",
            "objetivo": "Use if e subtração (-) para guardar diferenca_sinal > 0.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença sem sinal invertido",
                    "paragrafos": [
                        "Quando não sabemos qual leitura é maior, usar if permite subtrair o menor do maior.",
                        "Assim a diferença fica positiva e fácil de interpretar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Compare dois valores com if e calcule diferenca_sinal (> 0) usando -.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use if e subtração (-)."],
                ["Resultado", "diferenca_sinal deve ser > 0."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença entre leituras calculada! Energia atual: {energia}.",
            "dicas": [
                "Defina leitura_a = 40 e leitura_b = 25.",
                "Use if leitura_a >= leitura_b: diferenca_sinal = leitura_a - leitura_b.",
                "Adicione um else: para o caso inverso.",
            ],
        }
    ],
}