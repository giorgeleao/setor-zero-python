# -*- coding: utf-8 -*-
"""Fase 219 — Cidade 05 | Conceito: classificação em três faixas com if / elif / else."""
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
    faixa = env.get("classificacao_setor7")
    if tem_elif and isinstance(faixa, str) and len(faixa.strip()) > 0:
        return None
    if not tem_elif:
        return "Use if e elif (com else) para definir classificacao_setor7."
    return "Defina classificacao_setor7 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 219,
    "titulo": "Três Faixas na Cidade 05",
    "conceito_logica": "Decisão encadeada com if / elif / else na Cidade 05",
    "boas_vindas_aria": "Na Fase 219 você classifica o sinal em três faixas usando if, elif e else.",
    "missoes": [
        {
            "titulo": "Definir classificacao_setor7 com if / elif / else",
            "objetivo": "Use if e elif (com else) para definir classificacao_setor7 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Encadeamento com elif",
                    "paragrafos": [
                        "O elif avalia uma segunda condição apenas quando o if inicial não se cumpre.",
                        "O else define o resultado para o restante dos valores.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica, use if / elif / else e atribua classificacao_setor7 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e elif (e else)."],
                ["Variável", "classificacao_setor7 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Classificação na Cidade 05 concluída! Energia atual: {energia}.",
            "dicas": [
                "Crie nivel = 65.",
                'Use if nivel < 30: classificacao_setor7 = "inicial" elif nivel < 70: classificacao_setor7 = "estavel" else: classificacao_setor7 = "maximo".',
                "Com nivel = 65, fica 'estavel'.",
            ],
        }
    ],
}