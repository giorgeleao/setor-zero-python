# -*- coding: utf-8 -*-
"""Fase 279 — Cidade 06 | Conceito: classificação em três faixas com if / elif / else."""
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
    faixa = env.get("classificacao_setor6_b")
    if tem_elif and isinstance(faixa, str) and len(faixa.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir classificacao_setor6_b."
    return "Defina classificacao_setor6_b como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 279,
    "titulo": "Três Faixas na Cidade 06",
    "conceito_logica": "Decisão encadeada com if / elif / else na Cidade 06",
    "boas_vindas_aria": "Na Fase 279 você classifica o sinal em três faixas usando if, elif e else na Cidade 06.",
    "missoes": [
        {
            "titulo": "Definir classificacao_setor6_b com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir classificacao_setor6_b como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Faixas com elif no Setor 6",
                    "paragrafos": [
                        "O elif avalia uma segunda faixa apenas quando a primeira condição não se cumpre.",
                        "O else trata os valores restantes.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica, use if / elif / else e atribua classificacao_setor6_b (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "classificacao_setor6_b deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Classificação na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 75.",
                'Use if sinal < 30: classificacao_setor6_b = "baixo" elif sinal < 70: classificacao_setor6_b = "medio" else: classificacao_setor6_b = "alto".',
                "Com sinal = 75, fica 'alto'.",
            ],
        }
    ],
}