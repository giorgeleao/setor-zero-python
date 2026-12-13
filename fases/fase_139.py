# -*- coding: utf-8 -*-
"""Fase 139 — Cidade 03 | Conceito: acumular valores acima de um piso em for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    soma = env.get("soma_piso")
    if tem_for and tem_if and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_if):
        return "Use for e if para somar apenas valores acima do piso em soma_piso."
    return "A variável soma_piso deve chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 139,
    "titulo": "Soma Acima do Piso em for",
    "conceito_logica": "Acumulador filtrado por valor mínimo dentro de laço for",
    "boas_vindas_aria": "Na Fase 139 você percorre uma faixa com for e acumula em soma_piso só o que supera o piso.",
    "missoes": [
        {
            "titulo": "Acumular soma_piso >= 12 com for e if",
            "objetivo": "Use for e if para somar valores >= 12 em soma_piso.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Piso de acumulação",
                    "paragrafos": [
                        "Filtrar por um valor mínimo dentro de um for evita que leituras fracas entrem no total.",
                        "Apenas o que passa no if é somado ao acumulador.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_piso = 0, use for e if e termine com soma_piso >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Meta", "soma_piso >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma acima do piso concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_piso = 0.",
                "Use for v in range(1, 8): e if v >= 4: soma_piso += v.",
                "4 + 5 + 6 + 7 resulta em 22 (>= 12).",
            ],
        }
    ],
}