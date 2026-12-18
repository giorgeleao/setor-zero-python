# -*- coding: utf-8 -*-
"""Fase 278 — Cidade 06 | Conceito: contar valores >= 5 dentro de laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    qtd = env.get("contagem_ge5_6")
    if tem_for and tem_if and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_if):
        return "Combine for e if para contar valores >= 5 em contagem_ge5_6."
    return "A variável contagem_ge5_6 deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 278,
    "titulo": "Contagem de Valores >= 5 no Setor 6",
    "conceito_logica": "Contador condicional (>= 5) dentro de repetição for",
    "boas_vindas_aria": "Na Fase 278 você percorre uma faixa com for e conta quantos itens são >= 5.",
    "missoes": [
        {
            "titulo": "Contar contagem_ge5_6 >= 3 com for e if",
            "objetivo": "Use for e if para contar pelo menos 3 itens >= 5 em contagem_ge5_6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar a partir de 5",
                    "paragrafos": [
                        "Usar >= 5 dentro de um if conta valores a partir de 5 na sequência.",
                        "Some +1 em contagem_ge5_6 cada vez que o teste passar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_ge5_6 = 0, use for e if e conte pelo menos 3 ocorrências.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Contador", "contagem_ge5_6 inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem >= 5 na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_ge5_6 = 0.",
                "Use for n in range(3, 9): e if n >= 5: contagem_ge5_6 += 1.",
                "5, 6, 7 e 8 atendem ao critério (total 4).",
            ],
        }
    ],
}