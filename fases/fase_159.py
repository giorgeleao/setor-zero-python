# -*- coding: utf-8 -*-
"""Fase 159 — Cidade 05 | Conceito: condição composta com and dentro de if."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_and = any(
        isinstance(no, ast.If)
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.And)
        for no in ast.walk(arvore)
    )
    ok = env.get("liberacao_dupla")
    if tem_if_and and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_and:
        return "Use uma condição com and dentro de um if para definir liberacao_dupla."
    return "A variável liberacao_dupla deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 159,
    "titulo": "Critério Duplo com and no if",
    "conceito_logica": "Decisão condicional exigindo dois critérios simultâneos com and",
    "boas_vindas_aria": "Na Fase 159 você exige dois critérios ao mesmo tempo dentro de um if usando and.",
    "missoes": [
        {
            "titulo": "Ativar liberacao_dupla com if ... and ...",
            "objetivo": "Use if com and e deixe liberacao_dupla = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Dupla exigência no if",
                    "paragrafos": [
                        "Quando o if usa and, o bloco interno só roda se todas as condições ligadas por and forem verdadeiras.",
                        "Se qualquer uma falhar, o bloco é ignorado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis de controle, use if com and e atribua liberacao_dupla = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "if deve conter and."],
                ["Resultado", "liberacao_dupla deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Critério duplo validado! Energia atual: {energia}.",
            "dicas": [
                "Defina chave = 1 e carga = 90.",
                "Use if chave == 1 and carga >= 50: liberacao_dupla = True.",
                "Ambas as condições são verdadeiras.",
            ],
        }
    ],
}