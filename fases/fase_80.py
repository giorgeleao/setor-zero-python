# -*- coding: utf-8 -*-
"""Fase 80 — Cidade 02: Malha Conectada | Conceito: combinar repetição, decisão e saída."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    pontos = env.get("pontos_malha")
    if (
        tem_loop
        and tem_if
        and tem_print
        and isinstance(pontos, (int, float))
        and not isinstance(pontos, bool)
        and pontos >= 20
        and len(saida.strip()) > 0
    ):
        return None
    if not tem_loop or not tem_if:
        return "Combine um laço (for ou while) com uma condição if para calcular pontos_malha."
    if not tem_print or len(saida.strip()) == 0:
        return "Use print(...) para exibir o resultado final da malha."
    return "Faça pontos_malha chegar a pelo menos 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 80,
    "titulo": "Síntese Operacional da Malha",
    "conceito_logica": "Integração de laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 80 você junta repetição, decisão e print() em um único fluxo lógico da Malha Conectada.",
    "missoes": [
        {
            "titulo": "Integrar laço, decisão e print",
            "objetivo": "Use laço (for/while), if, print() e deixe pontos_malha >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Integração de blocos",
                    "paragrafos": [
                        "Programas reais combinam repetição para percorrer passos, decisão para filtrar e print para comunicar.",
                        "Organize cada bloco com clareza e confira a indentação.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule pontos_malha >= 20 usando laço e if, e exiba uma mensagem com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Blocos", "Use laço (for/while), if e print()."],
                ["Resultado", "pontos_malha >= 20 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Síntese operacional concluída com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Inicie pontos_malha = 0 antes de um for i in range(5):.",
                "Dentro do for, use if i >= 1: pontos_malha += 5.",
                "Ao final, chame print(pontos_malha).",
            ],
        }
    ],
}