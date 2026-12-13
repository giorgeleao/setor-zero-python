# -*- coding: utf-8 -*-
"""Fase 179 — Cidade 06 | Conceito: classificação em três faixas com if / elif / else."""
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
    nivel_txt = env.get("classificacao_setor6")
    if tem_elif and isinstance(nivel_txt, str) and len(nivel_txt.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir classificacao_setor6."
    return "Defina classificacao_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 179,
    "titulo": "Classificação em Três Faixas",
    "conceito_logica": "Decisão encadeada com if / elif / else na Cidade 06",
    "boas_vindas_aria": "Na Fase 179 você classifica o sinal em três faixas usando if, elif e else.",
    "missoes": [
        {
            "titulo": "Definir classificacao_setor6 com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir classificacao_setor6 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Faixas com elif",
                    "paragrafos": [
                        "O elif avalia uma segunda faixa apenas quando a primeira condição não é atendida.",
                        "O else trata o caso restante.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável de sinal, use if / elif / else e atribua classificacao_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "classificacao_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Classificação em três faixas concluída! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 50.",
                'Use if sinal < 25: classificacao_setor6 = "fraco" elif sinal < 60: classificacao_setor6 = "medio" else: classificacao_setor6 = "forte".',
                "Com sinal = 50, fica 'medio'.",
            ],
        }
    ],
}