# -*- coding: utf-8 -*-
"""Fase 214 — Cidade 05 | Conceito: guardar expressão com not e or em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_or = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "via_aberta7" for t in no.targets)
        and isinstance(no.value, ast.BoolOp)
        and isinstance(no.value.op, ast.Or)
        for no in ast.walk(arvore)
    )
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    val = env.get("via_aberta7")
    if tem_assign_or and tem_not and isinstance(val, bool) and val is True:
        return None
    if not (tem_assign_or and tem_not):
        return "Atribua uma expressão com or e not à variável via_aberta7."
    return "A expressão deve resultar em True para via_aberta7."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 214,
    "titulo": "Expressão com not e or em Variável",
    "conceito_logica": "Armazenar expressão lógica combinando not e or em variável",
    "boas_vindas_aria": "Na Fase 214 você guarda uma expressão com not e or direto em via_aberta7.",
    "missoes": [
        {
            "titulo": "Definir via_aberta7 = True com not e or",
            "objetivo": "Faça via_aberta7 receber uma expressão com not e or que avalie True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: not + or em variável",
                    "paragrafos": [
                        "Guardar uma expressão com not e or em variável ajuda a nomear regras de liberação.",
                        "Basta que uma das partes seja verdadeira para o or resultar em True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis e faça via_aberta7 receber expressão com not e or avaliando True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "via_aberta7 deve usar or e not."],
                ["Resultado", "via_aberta7 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Expressão com not e or armazenada! Energia atual: {energia}.",
            "dicas": [
                "Crie rota_extra = True e fechada = True.",
                "Escreva via_aberta7 = rota_extra or (not fechada).",
                "Como rota_extra é True, o resultado final é True.",
            ],
        }
    ],
}