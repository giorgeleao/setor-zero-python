# -*- coding: utf-8 -*-
"""Fase 104 — Cidade 03: Núcleo Violeta | Conceito: comparação encadeada em Python."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_enc = any(isinstance(no, ast.Compare) and len(no.comparators) >= 2 for no in ast.walk(arvore))
    ok = env.get("dentro_janela")
    if tem_enc and isinstance(ok, bool) and ok is True:
        return None
    if not tem_enc:
        return "Use uma comparação encadeada (com dois operadores na mesma expressão, ex.: 10 <= x <= 50)."
    return "A variável dentro_janela precisa ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 104,
    "titulo": "Comparação Encadeada",
    "conceito_logica": "Encadeamento de comparações (limite_inf <= x <= limite_sup)",
    "boas_vindas_aria": "Na Fase 104 você usa a comparação encadeada do Python para checar intervalos de forma limpa.",
    "missoes": [
        {
            "titulo": "Validar dentro_janela com comparação encadeada",
            "objetivo": "Use comparação encadeada e deixe dentro_janela = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparação encadeada",
                    "paragrafos": [
                        "Em Python, você pode escrever 10 <= frequencia <= 100 em uma única linha legível.",
                        "Ela confere se frequencia está ao mesmo tempo acima/igual a 10 e abaixo/igual a 100.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável dentro de uma faixa, use comparação encadeada e defina dentro_janela = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Sintaxe", "Use uma comparação com pelo menos 2 comparadores."],
                ["Resultado", "dentro_janela deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Comparação encadeada validada! Energia atual: {energia}.",
            "dicas": [
                "Defina freq = 42.",
                "Use dentro_janela = 10 <= freq <= 100.",
                "42 está entre 10 e 100, então resulta em True.",
            ],
        }
    ],
}