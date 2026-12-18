# -*- coding: utf-8 -*-
"""Fase 249 — Cidade 05 | Conceito: classificação em três faixas com if / elif / else."""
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
    est = env.get("estabilidade_setor5")
    if tem_elif and isinstance(est, str) and len(est.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir estabilidade_setor5."
    return "Defina estabilidade_setor5 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 249,
    "titulo": "Estabilidade em Três Faixas",
    "conceito_logica": "Decisão encadeada com if / elif / else no fechamento da Cidade 05",
    "boas_vindas_aria": "Na Fase 249 você avalia a estabilidade da Cidade 05 em três faixas usando if, elif e else.",
    "missoes": [
        {
            "titulo": "Definir estabilidade_setor5 com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir estabilidade_setor5 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Três níveis de estabilidade",
                    "paragrafos": [
                        "Encadear if, elif e else permite classificar o estado em três faixas claras antes do encerramento.",
                        "Confira se estabilidade_setor5 recebe um texto não vazio.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável de estabilidade, use if / elif / else e atribua estabilidade_setor5 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "estabilidade_setor5 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estabilidade da Cidade 05 avaliada! Energia atual: {energia}.",
            "dicas": [
                "Crie indice = 85.",
                'Use if indice < 40: estabilidade_setor5 = "instavel" elif indice < 75: estabilidade_setor5 = "moderada" else: estabilidade_setor5 = "estavel".',
                "Com indice = 85, fica 'estavel'.",
            ],
        }
    ],
}