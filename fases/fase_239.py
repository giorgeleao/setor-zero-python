# -*- coding: utf-8 -*-
"""Fase 239 — Cidade 05 | Conceito: classificação em três faixas com if / elif / else."""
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
    faixa = env.get("classificacao_setor5")
    if tem_elif and isinstance(faixa, str) and len(faixa.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir classificacao_setor5."
    return "Defina classificacao_setor5 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 239,
    "titulo": "Três Faixas na Cidade 05",
    "conceito_logica": "Decisão encadeada com if / elif / else na Cidade 05",
    "boas_vindas_aria": "Na Fase 239 você classifica o sinal em três faixas usando if, elif e else na Cidade 05.",
    "missoes": [
        {
            "titulo": "Definir classificacao_setor5 com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir classificacao_setor5 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Faixas encadeadas",
                    "paragrafos": [
                        "O elif avalia uma segunda condição apenas quando a primeira não é atendida.",
                        "O else define o resultado para o restante dos valores.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica, use if / elif / else e atribua classificacao_setor5 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "classificacao_setor5 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Classificação na Cidade 05 concluída! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 80.",
                'Use if sinal < 30: classificacao_setor5 = "baixo" elif sinal < 70: classificacao_setor5 = "medio" else: classificacao_setor5 = "alto".',
                "Com sinal = 80, fica 'alto'.",
            ],
        }
    ],
}