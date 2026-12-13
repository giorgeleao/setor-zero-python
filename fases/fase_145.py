# -*- coding: utf-8 -*-
"""Fase 145 — Cidade 03 | Conceito: testar valor estritamente positivo (> 0) com if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    pos = env.get("sinal_positivo")
    if tem_if_else and isinstance(pos, bool) and pos is True:
        return None
    if not tem_if_else:
        return "Use if e else para testar se o valor é maior que 0 e definir sinal_positivo."
    return "A variável sinal_positivo deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 145,
    "titulo": "Teste de Positividade (> 0)",
    "conceito_logica": "Verificação de valor estritamente positivo com if e else",
    "boas_vindas_aria": "Na Fase 145 você verifica se um sinal é estritamente maior que 0 usando if e else.",
    "missoes": [
        {
            "titulo": "Confirmar sinal_positivo = True com if/else",
            "objetivo": "Use if e else testando > 0 para deixar sinal_positivo = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estritamente maior que zero",
                    "paragrafos": [
                        "Um valor > 0 é estritamente positivo (diferente de 0 e de números negativos).",
                        "Com if e else, você cobre tanto o caso positivo quanto o caso zero/negativo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável > 0, use if e else e deixe sinal_positivo = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "sinal_positivo deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Positividade confirmada! Energia atual: {energia}.",
            "dicas": [
                "Crie leitura = 14.",
                "Use if leitura > 0: sinal_positivo = True else: sinal_positivo = False.",
                "14 > 0 é verdadeiro.",
            ],
        }
    ],
}