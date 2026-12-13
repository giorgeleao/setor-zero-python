# -*- coding: utf-8 -*-
"""Fase 235 — Cidade 05 | Conceito: contar valores >= 6 dentro de laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    qtd = env.get("contagem_ge6_5")
    if tem_for and tem_if and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_if):
        return "Combine for e if para contar valores >= 6 em contagem_ge6_5."
    return "A variável contagem_ge6_5 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 235,
    "titulo": "Contagem de Valores >= 6",
    "conceito_logica": "Contador condicional (>= 6) dentro de repetição for",
    "boas_vindas_aria": "Na Fase 235 você percorre uma faixa com for e conta quantos itens são >= 6.",
    "missoes": [
        {
            "titulo": "Contar contagem_ge6_5 >= 2 com for e if",
            "objetivo": "Use for e if para contar pelo menos 2 itens >= 6 em contagem_ge6_5.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar a partir de 6",
                    "paragrafos": [
                        "Usar >= 6 dentro de um if conta valores a partir de 6 na sequência.",
                        "Some +1 em contagem_ge6_5 a cada ocorrência aprovada.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_ge6_5 = 0, use for e if e conte pelo menos 2 ocorrências.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Contador", "contagem_ge6_5 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem >= 6 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_ge6_5 = 0.",
                "Use for n in range(4, 9): e if n >= 6: contagem_ge6_5 += 1.",
                "6, 7 e 8 atendem ao critério (total 3).",
            ],
        }
    ],
}