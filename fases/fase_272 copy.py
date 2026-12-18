# -*- coding: utf-8 -*-
"""Fase 272 — Cidade 06 | Conceito: resto com % dentro de if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else_mod = any(
        isinstance(no, ast.If)
        and len(no.orelse) > 0
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mod) for m in ast.walk(no.test))
        for no in ast.walk(arvore)
    )
    paridade = env.get("paridade_setor6")
    if tem_if_else_mod and isinstance(paridade, str) and len(paridade.strip()) > 0:
        return None
    if not tem_if_else_mod:
        return "Use if e else com % na condição para definir paridade_setor6."
    return "Defina paridade_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 272,
    "titulo": "Teste de Resto (%) em if / else",
    "conceito_logica": "Classificação textual com operador % na condição de if / else",
    "boas_vindas_aria": "Na Fase 272 você usa % dentro da condição de if / else para definir paridade_setor6.",
    "missoes": [
        {
            "titulo": "Definir paridade_setor6 com if/else usando %",
            "objetivo": "Use if e else com % para definir paridade_setor6 como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: % direto no teste de if / else",
                    "paragrafos": [
                        "Testar n % 2 == 0 na condição do if permite escolher um texto para pares e outro no else para ímpares.",
                        "Confira se paridade_setor6 recebe um texto não vazio.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com % e defina paridade_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else com % na condição."],
                ["Variável", "paridade_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Teste de resto em if/else concluído! Energia atual: {energia}.",
            "dicas": [
                "Crie pulso = 12.",
                'Use if pulso % 2 == 0: paridade_setor6 = "par" else: paridade_setor6 = "impar".',
                "12 % 2 é 0, então fica 'par'.",
            ],
        }
    ],
}