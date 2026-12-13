# -*- coding: utf-8 -*-
"""Fase 116 — Cidade 03: Núcleo Violeta | Conceito: testar paridade com % 2."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    paridade = env.get("paridade")
    if tem_mod and tem_if and isinstance(paridade, str) and len(paridade.strip()) > 0:
        return None
    if not (tem_mod and tem_if):
        return "Use % 2 dentro de uma condição if para classificar paridade."
    return "Defina a variável paridade com um texto (ex.: 'par' ou 'impar')."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 116,
    "titulo": "Classificação Par ou Ímpar (% 2)",
    "conceito_logica": "Teste de paridade usando resto da divisão por 2 (% 2)",
    "boas_vindas_aria": "Na Fase 116 você usa % 2 para descobrir se um número é par ou ímpar.",
    "missoes": [
        {
            "titulo": "Classificar paridade usando % 2",
            "objetivo": "Use % 2 e if para definir paridade como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Paridade com % 2",
                    "paragrafos": [
                        "Dividir um número inteiro por 2 e olhar o resto (%) revela sua paridade: resto 0 indica par; resto 1 indica ímpar.",
                        "Esse teste aparece em alternância de turnos, índices e distribuição em filas.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, teste o resto com % 2 em um if e defina paridade (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use % e if."],
                ["Variável", "paridade deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Paridade verificada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina num = 8.",
                'Use if num % 2 == 0: paridade = "par" else: paridade = "impar".',
                "8 % 2 é igual a 0, então é par.",
            ],
        }
    ],
}