# -*- coding: utf-8 -*-
"""Fase 176 — Cidade 06 | Conceito: acumular com += 4 em laço while até teto."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_while6")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 20:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_while6."
    return "A variável carga_while6 deve atingir >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 176,
    "titulo": "Acumulador em Saltos de 4 com while",
    "conceito_logica": "Incremento por salto fixo (+= 4) em repetição while",
    "boas_vindas_aria": "Na Fase 176 você soma de 4 em 4 dentro de um while até carga_while6 atingir pelo menos 20.",
    "missoes": [
        {
            "titulo": "Elevar carga_while6 >= 20 com while",
            "objetivo": "Use while e some até carga_while6 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos em while",
                    "paragrafos": [
                        "Usar += 4 dentro de um while faz o valor avançar em degraus de 4 unidades.",
                        "Verifique a condição do while para parar no ponto certo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_while6 = 0, use while e some até carga_while6 >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_while6 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 4 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_while6 = 0.",
                "Use while carga_while6 < 20: e dentro faça carga_while6 += 4.",
                "0 -> 4 -> 8 -> 12 -> 16 -> 20.",
            ],
        }
    ],
}