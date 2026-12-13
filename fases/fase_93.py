# -*- coding: utf-8 -*-
"""Fase 93 — Cidade 02: Malha Conectada | Conceito: soma ponderada com pesos e multiplicação."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_add = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add) for no in ast.walk(arvore))
    ponderado = env.get("total_ponderado")
    if tem_mult and tem_add and isinstance(ponderado, (int, float)) and not isinstance(ponderado, bool) and ponderado >= 20:
        return None
    if not (tem_mult and tem_add):
        return "Combine multiplicação (*) e soma (+) para calcular total_ponderado."
    return "A variável total_ponderado deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 93,
    "titulo": "Soma Ponderada da Rede",
    "conceito_logica": "Cálculo de soma ponderada (valor * peso + valor * peso)",
    "boas_vindas_aria": "Na Fase 93 você multiplica cada leitura pelo seu peso e soma tudo para obter o total ponderado.",
    "missoes": [
        {
            "titulo": "Calcular total_ponderado",
            "objetivo": "Use * e + para calcular total_ponderado >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma ponderada",
                    "paragrafos": [
                        "Nem toda medida tem o mesmo peso: uma linha principal pode ter peso maior que uma linha secundária.",
                        "Multiplicamos cada valor pelo seu peso e somamos os resultados.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule total_ponderado combinando * e + até atingir >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Utilize * e + no código."],
                ["Resultado", "total_ponderado deve valer >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Total ponderado calculado! Energia atual: {energia}.",
            "dicas": [
                "Use valores e pesos, por exemplo v1 = 10, p1 = 2, v2 = 5, p2 = 2.",
                "Calcule total_ponderado = v1 * p1 + v2 * p2.",
                "10 * 2 + 5 * 2 resulta em 30 (>= 20).",
            ],
        }
    ],
}