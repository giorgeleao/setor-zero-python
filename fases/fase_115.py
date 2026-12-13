# -*- coding: utf-8 -*-
"""Fase 115 — Cidade 03: Núcleo Violeta | Conceito: validar valor não negativo com if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    valido = env.get("entrada_valida")
    if tem_if_else and isinstance(valido, bool) and valido is True:
        return None
    if not tem_if_else:
        return "Use if e else para validar se a entrada não é negativa."
    return "A variável entrada_valida deve ser True para um valor válido."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 115,
    "titulo": "Validação de Entrada com if / else",
    "conceito_logica": "Validação de domínio (valor >= 0) com ramificação if e else",
    "boas_vindas_aria": "Na Fase 115 você valida se um valor de entrada está dentro do domínio permitido (>= 0) usando if e else.",
    "missoes": [
        {
            "titulo": "Validar entrada_valida com if e else",
            "objetivo": "Use if e else para testar valor >= 0 e definir entrada_valida = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Validação de entrada",
                    "paragrafos": [
                        "Antes de processar um número, muitos programas verificam se ele faz sentido (por exemplo, não ser negativo).",
                        "Com if e else, você trata tanto o caso válido quanto o caso inválido.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável >= 0, valide com if e else e deixe entrada_valida = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "entrada_valida deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Entrada validada no Núcleo Violeta! Energia atual: {energia}.",
            "dicas": [
                "Defina qtd = 12.",
                "Use if qtd >= 0: entrada_valida = True else: entrada_valida = False.",
                "Confira a indentação dos dois blocos.",
            ],
        }
    ],
}