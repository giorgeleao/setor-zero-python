# -*- coding: utf-8 -*-
"""Fase 293 — Cidade 06 | Conceito: laço while acumulando com += 6 até >= 24."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_while6_e")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 24:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_while6_e."
    return "A variável carga_while6_e deve atingir >= 24."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 293,
    "titulo": "Acumulador em Saltos de 6 no Setor 6",
    "conceito_logica": "Incremento por salto fixo (+= 6) em repetição while",
    "boas_vindas_aria": "Na Fase 293 você soma de 6 em 6 dentro de um while até carga_while6_e atingir pelo menos 24.",
    "missoes": [
        {
            "titulo": "Elevar carga_while6_e >= 24 com while",
            "objetivo": "Use while e some até carga_while6_e >= 24.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 6 no Setor 6",
                    "paragrafos": [
                        "Usar += 6 dentro de um while faz o acumulador avançar em degraus maiores de 6 unidades.",
                        "Verifique a condição do while para parar quando atingir >= 24.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_while6_e = 0, use while e some até carga_while6_e >= 24.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_while6_e >= 24."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 6 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_while6_e = 0.",
                "Use while carga_while6_e < 24: e dentro faça carga_while6_e += 6.",
                "0 -> 6 -> 12 -> 18 -> 24.",
            ],
        }
    ],
}