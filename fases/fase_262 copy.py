# -*- coding: utf-8 -*-
"""Fase 262 — Cidade 06 | Conceito: rótulo textual com < em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    rotulo = env.get("rotulo_setor6")
    if tem_if_else and isinstance(rotulo, str) and len(rotulo.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para definir rotulo_setor6."
    return "Defina rotulo_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 262,
    "titulo": "Rótulo com < em if / else",
    "conceito_logica": "Decisão if / else com < definindo rótulo textual",
    "boas_vindas_aria": "Na Fase 262 você usa if e else com < para definir rotulo_setor6 como texto.",
    "missoes": [
        {
            "titulo": "Definir rotulo_setor6 com if e else",
            "objetivo": "Use if e else para atribuir um texto a rotulo_setor6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparação < em if / else",
                    "paragrafos": [
                        "Usar < dentro de um if / else permite escolher um texto quando o valor está abaixo de um limiar.",
                        "O else define o texto quando o valor não está abaixo desse limiar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com < e defina rotulo_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Variável", "rotulo_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Rótulo da Cidade 06 definido! Energia atual: {energia}.",
            "dicas": [
                "Crie oscilacao = 8.",
                'Use if oscilacao < 15: rotulo_setor6 = "baixo" else: rotulo_setor6 = "alto".',
                "Com oscilacao = 8, rotulo_setor6 fica 'baixo'.",
            ],
        }
    ],
}