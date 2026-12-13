# -*- coding: utf-8 -*-
"""Fase 185 — Cidade 06 | Conceito: contar valores estritamente maiores que 3 em for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    qtd = env.get("contagem_maior3")
    if tem_for and tem_if and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_if):
        return "Combine for e if para contar valores > 3 em contagem_maior3."
    return "A variável contagem_maior3 deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 185,
    "titulo": "Contagem de Valores > 3",
    "conceito_logica": "Contador condicional (> 3) dentro de repetição for",
    "boas_vindas_aria": "Na Fase 185 você percorre uma faixa com for e conta quantos itens são maiores que 3.",
    "missoes": [
        {
            "titulo": "Contar contagem_maior3 >= 3 com for e if",
            "objetivo": "Use for e if para contar pelo menos 3 itens > 3 em contagem_maior3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar com >",
                    "paragrafos": [
                        "Usar > 3 dentro do if conta apenas valores estritamente acima de 3.",
                        "Some +1 em contagem_maior3 a cada ocorrência aprovada.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_maior3 = 0, use for e if e conte pelo menos 3 ocorrências.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Contador", "contagem_maior3 inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem > 3 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_maior3 = 0.",
                "Use for n in range(1, 8): e if n > 3: contagem_maior3 += 1.",
                "4, 5, 6 e 7 são maiores que 3 (total 4).",
            ],
        }
    ],
}