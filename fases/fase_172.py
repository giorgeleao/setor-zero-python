# -*- coding: utf-8 -*-
"""Fase 172 — Cidade 04 | Conceito: calcular resto da divisão com operador %."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    resto = env.get("sobra_ciclo")
    if tem_mod and isinstance(resto, int) and not isinstance(resto, bool) and resto >= 3:
        return None
    if not tem_mod:
        return "Use o operador % para calcular sobra_ciclo."
    return "A variável sobra_ciclo deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 172,
    "titulo": "Sobra de Ciclo com %",
    "conceito_logica": "Cálculo de resto da divisão usando operador %",
    "boas_vindas_aria": "Na Fase 172 você usa % para descobrir a sobra de uma divisão em sobra_ciclo.",
    "missoes": [
        {
            "titulo": "Calcular sobra_ciclo >= 3 usando %",
            "objetivo": "Use % e deixe sobra_ciclo como inteiro >= 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Resto da divisão (%)",
                    "paragrafos": [
                        "O operador % devolve o que sobra após uma divisão inteira.",
                        "Por exemplo, 17 % 7 deixa sobra 3.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule sobra_ciclo usando % com valor inteiro >= 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use %."],
                ["Resultado", "sobra_ciclo inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sobra calculada com %! Energia atual: {energia}.",
            "dicas": [
                "Experimente sobra_ciclo = 19 % 8.",
                "19 dividido por 8 é 2 com resto 3 (>= 3).",
                "Confira o nome da variável: sobra_ciclo.",
            ],
        }
    ],
}