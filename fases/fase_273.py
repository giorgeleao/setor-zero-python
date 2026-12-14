# -*- coding: utf-8 -*-
"""Fase 273 — Cidade 06 | Conceito: laço while acumulando com += 4 até >= 20."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_while6_c")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 20:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_while6_c."
    return "A variável carga_while6_c deve atingir >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 273,
    "titulo": "Acumulador em Saltos de 4 no Setor 6",
    "conceito_logica": "Incremento por salto fixo (+= 4) em repetição while",
    "boas_vindas_aria": "Na Fase 273 você soma de 4 em 4 dentro de um while até carga_while6_c atingir pelo menos 20.",
    "missoes": [
        {
            "titulo": "Elevar carga_while6_c >= 20 com while",
            "objetivo": "Use while e some até carga_while6_c >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 4 no Setor 6",
                    "paragrafos": [
                        "Usar += 4 dentro de um while faz carga_while6_c subir em etapas de 4 unidades.",
                        "Confira a condição de parada para atingir >= 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_while6_c = 0, use while e some até carga_while6_c >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_while6_c >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 4 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_while6_c = 0.",
                "Use while carga_while6_c < 20: e dentro faça carga_while6_c += 4.",
                "0 -> 4 -> 8 -> 12 -> 16 -> 20.",
            ],
        }
    ],
}