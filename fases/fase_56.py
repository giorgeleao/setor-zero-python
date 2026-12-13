# -*- coding: utf-8 -*-
"""Fase 56 — Cidade 02: Malha Conectada | Conceito: estrutura condicional if e comparação."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    status = env.get("status")
    if tem_if and isinstance(status, str) and len(status.strip()) > 0:
        return None
    if not tem_if:
        return "Use uma estrutura if com condição de comparação para tomar a decisão."
    return "Dentro do bloco if, defina a variável status com um texto (ex.: status = 'estavel')."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 56,
    "titulo": "Decisão com if",
    "conceito_logica": "Condicional if e operadores de comparação",
    "boas_vindas_aria": "Na Fase 56 você ensina o programa a tomar decisões usando if e comparação.",
    "missoes": [
        {
            "titulo": "Avaliar condição com if",
            "objetivo": "Use um bloco if verdadeiro para definir a variável status como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if",
                    "paragrafos": [
                        "Um bloco if executa o código indentado apenas quando a condição é verdadeira.",
                        "Use : no final da linha do if e indente as linhas de dentro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if com condição verdadeira e defina status com um texto.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condicional", "Use pelo menos um bloco if."],
                ["Indentação", "Instruções dentro do if devem estar indentadas."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Decisão lógica aplicada na rede! Energia atual: {energia}.",
            "dicas": [
                "Defina uma variável como sinal = 80.",
                "Escreva if sinal >= 50: e, na linha de baixo com espaços, defina status.",
                'Exemplo: sinal = 80 / if sinal >= 50: /     status = "ok"',
            ],
        }
    ],
}