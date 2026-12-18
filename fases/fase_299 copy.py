# -*- coding: utf-8 -*-
"""Fase 299 — Cidade 06 | Conceito: classificação em três faixas com if / elif / else."""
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
    est = env.get("estabilidade_setor6")
    if tem_elif and isinstance(est, str) and len(est.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir estabilidade_setor6."
    return "Defina estabilidade_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 299,
    "titulo": "Estabilidade em Três Faixas no Setor 6",
    "conceito_logica": "Decisão encadeada com if / elif / else no fechamento da Cidade 06",
    "boas_vindas_aria": "Na Fase 299 você avalia a estabilidade da Cidade 06 em três faixas usando if, elif e else.",
    "missoes": [
        {
            "titulo": "Definir estabilidade_setor6 com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir estabilidade_setor6 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Três níveis de estabilidade no Setor 6",
                    "paragrafos": [
                        "Encadear if, elif e else permite classificar o estado em três faixas claras antes de fechar a Cidade 06.",
                        "Confira se estabilidade_setor6 recebe um texto não vazio.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável de estabilidade, use if / elif / else e atribua estabilidade_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "estabilidade_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estabilidade da Cidade 06 avaliada! Energia atual: {energia}.",
            "dicas": [
                "Crie indice = 88.",
                'Use if indice < 40: estabilidade_setor6 = "instavel" elif indice < 75: estabilidade_setor6 = "moderada" else: estabilidade_setor6 = "estavel".',
                "Com indice = 88, fica 'estavel'.",
            ],
        }
    ],
}