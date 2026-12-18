# -*- coding: utf-8 -*-
"""Fase 283 — Cidade 06 | Conceito: laço while acumulando com += 3 até >= 21."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_while6_d")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 21:
        return None
    if not tem_while:
        return "Use um laço while para acumular carga_while6_d."
    return "A variável carga_while6_d deve atingir >= 21."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 283,
    "titulo": "Acumulador em Saltos de 3 no Setor 6",
    "conceito_logica": "Incremento por salto fixo (+= 3) em repetição while",
    "boas_vindas_aria": "Na Fase 283 você soma de 3 em 3 dentro de um while até carga_while6_d atingir pelo menos 21.",
    "missoes": [
        {
            "titulo": "Elevar carga_while6_d >= 21 com while",
            "objetivo": "Use while e some até carga_while6_d >= 21.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos de 3 no Setor 6",
                    "paragrafos": [
                        "Usar += 3 dentro de um while faz carga_while6_d subir em etapas de 3 unidades.",
                        "Confira a condição de parada para encerrar quando alcançar >= 21.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_while6_d = 0, use while e some até carga_while6_d >= 21.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_while6_d >= 21."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador em saltos de 3 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_while6_d = 0.",
                "Use while carga_while6_d < 21: e dentro faça carga_while6_d += 3.",
                "0 -> 3 -> 6 -> 9 -> 12 -> 15 -> 18 -> 21.",
            ],
        }
    ],
}