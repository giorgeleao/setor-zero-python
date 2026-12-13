# -*- coding: utf-8 -*-
"""Fase 113 — Cidade 03: Núcleo Violeta | Conceito: encontrar o menor entre três valores."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ifs = [no for no in ast.walk(arvore) if isinstance(no, ast.If)]
    menor = env.get("menor_tres")
    if len(ifs) >= 2 and isinstance(menor, (int, float)) and not isinstance(menor, bool) and menor <= 10:
        return None
    if len(ifs) < 2:
        return "Use pelo menos dois blocos if para comparar os três valores e achar menor_tres."
    return "A variável menor_tres deve existir e valer <= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 113,
    "titulo": "Menor Entre Três Leituras",
    "conceito_logica": "Seleção do menor valor entre três variáveis com if",
    "boas_vindas_aria": "Na Fase 113 você compara três leituras do Núcleo Violeta para isolar o menor valor.",
    "missoes": [
        {
            "titulo": "Encontrar menor_tres entre três valores",
            "objetivo": "Use três leituras, pelo menos 2 blocos if e defina menor_tres <= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Menor entre três itens",
                    "paragrafos": [
                        "Assim como na busca do maior, você pode iniciar menor_tres com uma leitura e testar as demais com if.",
                        "Quando surge um número menor com <, atualizamos menor_tres.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina três valores, use pelo menos dois if e deixe menor_tres <= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Decisões", "Utilize ao menos 2 blocos if."],
                ["Resultado", "menor_tres deve ser <= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Menor valor entre três leituras encontrado! Energia atual: {energia}.",
            "dicas": [
                "Crie v1 = 18, v2 = 7 e v3 = 14.",
                "Comece com menor_tres = v1 e use if v2 < menor_tres: menor_tres = v2.",
                "Repita com if v3 < menor_tres: menor_tres = v3.",
            ],
        }
    ],
}