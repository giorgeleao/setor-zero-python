# -*- coding: utf-8 -*-
"""Fase 106 — Cidade 03: Núcleo Violeta | Conceito: condição composta com and no while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while_and = any(
        isinstance(no, ast.While)
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.And)
        for no in ast.walk(arvore)
    )
    passos = env.get("etapas_while")
    if tem_while_and and isinstance(passos, int) and not isinstance(passos, bool) and passos >= 3:
        return None
    if not tem_while_and:
        return "Coloque uma condição com and diretamente no while (ex.: while etapas_while < 4 and limite > 0:)."
    return "A variável etapas_while deve ser inteira e >= 3 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 106,
    "titulo": "Condição Dupla no while",
    "conceito_logica": "Critério composto com and na condição de continuidade do while",
    "boas_vindas_aria": "Na Fase 106 o while só continua enquanto duas condições forem verdadeiras ao mesmo tempo.",
    "missoes": [
        {
            "titulo": "Usar and na condição do while",
            "objetivo": "Escreva um while com and e deixe etapas_while >= 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Dupla condição no while",
                    "paragrafos": [
                        "Um while pode exigir dois critérios simultâneos usando and na própria linha do while.",
                        "Assim que qualquer uma das condições ficar falsa, o laço encerra.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie variáveis de controle, use while ... and ...: e termine com etapas_while >= 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "while deve ter condição composta com and."],
                ["Contador", "etapas_while inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Condição dupla no while validada! Energia atual: {energia}.",
            "dicas": [
                "Defina etapas_while = 0 e reserva = 10.",
                "Use while etapas_while < 4 and reserva > 0:.",
                "Dentro do laço, faça etapas_while += 1 e reserva -= 2.",
            ],
        }
    ],
}