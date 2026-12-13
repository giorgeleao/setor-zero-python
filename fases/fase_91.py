# -*- coding: utf-8 -*-
"""Fase 91 — Cidade 02: Malha Conectada | Conceito: bandeira booleana (True / False)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_bool = any(
        isinstance(no, ast.Constant) and isinstance(no.value, bool)
        for no in ast.walk(arvore)
    )
    flag = env.get("flag_estavel")
    if tem_bool and isinstance(flag, bool) and flag is True:
        return None
    if not tem_bool:
        return "Use um valor booleano explícito (True ou False) para controlar flag_estavel."
    return "A variável flag_estavel deve terminar com valor True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 91,
    "titulo": "Bandeira Booleana (flag)",
    "conceito_logica": "Uso de valores booleanos (True / False) como bandeira de estado",
    "boas_vindas_aria": "Na Fase 91 você usa uma variável booleana (True/False) como bandeira para indicar se a malha está estável.",
    "missoes": [
        {
            "titulo": "Controlar flag_estavel com booleano",
            "objetivo": "Use True/False no código e deixe flag_estavel igual a True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Variável booleana",
                    "paragrafos": [
                        "Valores booleanos têm apenas dois estados: True (verdadeiro) e False (falso), sem aspas.",
                        "São muito usados como bandeiras (flags) para marcar se algo aconteceu ou está válido.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use um valor booleano no código e garanta que flag_estavel seja True ao final.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Booleano", "Utilize True ou False no código."],
                ["Variável", "flag_estavel deve valer True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Bandeira booleana ativada! Energia atual: {energia}.",
            "dicas": [
                "Lembre-se de escrever True e False com a primeira letra maiúscula e sem aspas.",
                "Você pode começar com flag_estavel = False e atualizar para flag_estavel = True.",
                "Confira o nome exato da variável: flag_estavel.",
            ],
        }
    ],
}