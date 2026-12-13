# -*- coding: utf-8 -*-
"""Fase 142 — Cidade 04 | Conceito: encadeamento com if / elif / else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_elif = any(
        isinstance(no, ast.If)
        and len(no.orelse) == 1
        and isinstance(no.orelse[0], ast.If)
        for no in ast.walk(arvore)
    )
    faixa = env.get("faixa_carga")
    if tem_elif and isinstance(faixa, str) and len(faixa.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif para classificar em três faixas e definir faixa_carga."
    return "Defina faixa_carga como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 142,
    "titulo": "Três Faixas com if / elif / else",
    "conceito_logica": "Decisão em múltiplas faixas usando if, elif e else",
    "boas_vindas_aria": "Na Fase 142 você usa if, elif e else para classificar a carga em faixas.",
    "missoes": [
        {
            "titulo": "Classificar faixa_carga com if / elif / else",
            "objetivo": "Use if e elif (com else) e defina faixa_carga como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if / elif / else",
                    "paragrafos": [
                        "Quando há mais de dois cenários excludentes, elif testa a próxima condição apenas se o if anterior falhou.",
                        "O else cobre o restante quando nenhuma das condições anteriores foi verdadeira.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável de carga, use if / elif / else e defina faixa_carga (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "faixa_carga deve ser string não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Classificação por faixas concluída! Energia atual: {energia}.",
            "dicas": [
                "Defina carga = 75.",
                'Use if carga < 30: faixa_carga = "baixa" elif carga < 70: faixa_carga = "media" else: faixa_carga = "alta".',
                "Com carga = 75, faixa_carga fica 'alta'.",
            ],
        }
    ],
}