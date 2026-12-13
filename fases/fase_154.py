# -*- coding: utf-8 -*-
"""Fase 154 — Cidade 05 | Conceito: guardar expressão com or em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_or = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "via_disponivel" for t in no.targets)
        and isinstance(no.value, ast.BoolOp)
        and isinstance(no.value.op, ast.Or)
        for no in ast.walk(arvore)
    )
    val = env.get("via_disponivel")
    if tem_assign_or and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_or:
        return "Atribua diretamente uma expressão com or à variável via_disponivel."
    return "A expressão com or deve resultar em True para via_disponivel."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 154,
    "titulo": "Expressão com or em Variável",
    "conceito_logica": "Armazenar resultado lógico de or em variável",
    "boas_vindas_aria": "Na Fase 154 você guarda o resultado de uma expressão com or direto em via_disponivel.",
    "missoes": [
        {
            "titulo": "Definir via_disponivel = True com or",
            "objetivo": "Faça via_disponivel receber uma expressão com or que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: or como valor",
                    "paragrafos": [
                        "Assim como comparações, expressões com or produzem um resultado lógico que pode ser guardado em variável.",
                        "Basta que uma das alternativas seja verdadeira.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis e faça via_disponivel receber uma expressão com or avaliando True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "via_disponivel deve receber uma expressão com or."],
                ["Resultado", "via_disponivel deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Expressão com or armazenada! Energia atual: {energia}.",
            "dicas": [
                "Crie rota_1 = False e rota_2 = True.",
                "Escreva via_disponivel = rota_1 or rota_2.",
                "Como rota_2 é True, o resultado final é True.",
            ],
        }
    ],
}