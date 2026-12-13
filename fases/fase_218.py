# -*- coding: utf-8 -*-
"""Fase 218 — Cidade 05 | Conceito: contar valores menores que 4 (< 4) em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    qtd = env.get("contagem_menor4")
    if tem_for and tem_if and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_if):
        return "Combine for e if para contar valores < 4 em contagem_menor4."
    return "A variável contagem_menor4 deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 218,
    "titulo": "Contagem de Valores < 4",
    "conceito_logica": "Contador condicional (< 4) dentro de repetição for",
    "boas_vindas_aria": "Na Fase 218 você percorre uma faixa com for e conta quantos valores são menores que 4.",
    "missoes": [
        {
            "titulo": "Contar contagem_menor4 >= 3 com for e if",
            "objetivo": "Use for e if para contar pelo menos 3 itens < 4 em contagem_menor4.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar com <",
                    "paragrafos": [
                        "Usar < 4 dentro do if conta apenas valores estritamente abaixo de 4.",
                        "Some +1 em contagem_menor4 a cada ocorrência encontrada.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_menor4 = 0, use for e if e conte pelo menos 3 ocorrências.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Contador", "contagem_menor4 inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem < 4 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_menor4 = 0.",
                "Use for n in range(1, 7): e if n < 4: contagem_menor4 += 1.",
                "1, 2 e 3 são menores que 4 (total 3).",
            ],
        }
    ],
}