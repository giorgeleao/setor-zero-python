# -*- coding: utf-8 -*-
"""Fase 119 — Cidade 03: Núcleo Violeta | Conceito: usar not com variável booleana para liberar ação."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    liberado = env.get("acesso_liberado")
    if tem_not and tem_if and isinstance(liberado, bool) and liberado is True:
        return None
    if not (tem_not and tem_if):
        return "Use not dentro de uma condição if para testar a ausência de bloqueio."
    return "A variável acesso_liberado deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 119,
    "titulo": "Liberação com if not",
    "conceito_logica": "Condicional com not sobre variável booleana",
    "boas_vindas_aria": "Na Fase 119 você usa if not para liberar o acesso quando a variável de bloqueio está falsa.",
    "missoes": [
        {
            "titulo": "Liberar acesso_liberado usando if not",
            "objetivo": "Use if not e deixe acesso_liberado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if not",
                    "paragrafos": [
                        "Escrever if not bloqueado: lê-se de forma natural: 'se não estiver bloqueado'.",
                        "Quando bloqueado é False, not bloqueado torna-se True e o bloco roda.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina bloqueado = False, use if not bloqueado: e defina acesso_liberado = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use not e if."],
                ["Resultado", "acesso_liberado deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acesso liberado com if not! Energia atual: {energia}.",
            "dicas": [
                "Comece com bloqueado = False e acesso_liberado = False.",
                "Use if not bloqueado: e dentro faça acesso_liberado = True.",
                "Confira a indentação após os dois-pontos.",
            ],
        }
    ],
}