# -*- coding: utf-8 -*-
"""Fase 95 — Cidade 02: Malha Conectada | Conceito: filtrar e acumular itens em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    soma_filtrada = env.get("soma_filtrada")
    if tem_for and tem_if and isinstance(soma_filtrada, (int, float)) and not isinstance(soma_filtrada, bool) and soma_filtrada >= 8:
        return None
    if not (tem_for and tem_if):
        return "Use for e if juntos para somar apenas os valores que passam no filtro."
    return "A variável soma_filtrada precisa chegar a pelo menos 8."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 95,
    "titulo": "Filtro e Soma em Laço for",
    "conceito_logica": "Filtragem condicional (if) combinada com acumulador em for",
    "boas_vindas_aria": "Na Fase 95 você percorre uma faixa com for e soma em soma_filtrada apenas o que passa no if.",
    "missoes": [
        {
            "titulo": "Calcular soma_filtrada com for e if",
            "objetivo": "Combine for e if para acumular soma_filtrada >= 8.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Filtrar ao percorrer",
                    "paragrafos": [
                        "Nem todo passo de um laço deve entrar no total: o if dentro do for atua como um filtro.",
                        "Somente os itens que atendem à condição são somados ao acumulador.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_filtrada = 0, use for e if e termine com soma_filtrada >= 8.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if no código."],
                ["Meta", "soma_filtrada deve ser >= 8."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Filtro aplicado e soma registrada! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_filtrada = 0.",
                "Use for n in range(1, 7): e dentro teste if n >= 4:.",
                "Se fizer soma_filtrada += n para n >= 4, soma 4 + 5 + 6 = 15.",
            ],
        }
    ],
}