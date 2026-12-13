# -*- coding: utf-8 -*-
"""Fase 58 — Cidade 02: Malha Conectada | Conceito: laço for com range()."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    passos = env.get("passos_feitos")
    if tem_for and isinstance(passos, int) and not isinstance(passos, bool) and passos >= 3:
        return None
    if not tem_for:
        return "Use um laço for com range(...) para repetir ações na malha."
    return "Atualize a variável passos_feitos dentro do for até alcançar pelo menos 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 58,
    "titulo": "Varredura com for e range()",
    "conceito_logica": "Repetição controlada com for e range()",
    "boas_vindas_aria": "Na Fase 58 você usa for e range() para repetir instruções sem copiar e colar código.",
    "missoes": [
        {
            "titulo": "Repetir verificação com for",
            "objetivo": "Use for ... in range(...) e deixe passos_feitos >= 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: for e range()",
                    "paragrafos": [
                        "range(4) gera uma sequência de 4 passos (0, 1, 2, 3).",
                        "O laço for percorre essa sequência executando o bloco indentado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie passos_feitos = 0, use for i in range(...) e incremente passos_feitos dentro do laço.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range(...)."],
                ["Contador", "passos_feitos deve ser um inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Varredura com for concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com passos_feitos = 0 fora do laço.",
                "Escreva for i in range(4): e, indentado, passos_feitos += 1.",
                "Confira se os espaços de indentação estão alinhados.",
            ],
        }
    ],
}