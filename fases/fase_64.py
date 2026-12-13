# -*- coding: utf-8 -*-
"""Fase 64 — Cidade 02: Malha Conectada | Conceito: inversão lógica com not."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    seguro = env.get("seguro")
    if tem_not and isinstance(seguro, bool) and seguro is True:
        return None
    if not tem_not:
        return "Use o operador not para inverter um valor ou condição lógica."
    return "A variável seguro precisa ficar True usando not."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 64,
    "titulo": "Inversão de Estado com not",
    "conceito_logica": "Operador lógico not (negação / inversão)",
    "boas_vindas_aria": "Na Fase 64 você usa not para inverter uma condição — útil quando é mais claro testar o que NÃO está bloqueado.",
    "missoes": [
        {
            "titulo": "Definir seguro usando not",
            "objetivo": "Use not e deixe a variável seguro com valor booleano True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador not",
                    "paragrafos": [
                        "O operador not inverte o valor lógico: not False vira True e not True vira False.",
                        "Ajuda a escrever condições mais legíveis sem dupla negação confusa.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use not em sua lógica e defina seguro = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Utilize not no código."],
                ["Resultado", "seguro deve terminar com valor True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado seguro validado com not! Energia atual: {energia}.",
            "dicas": [
                "Crie uma variável como bloqueio = False.",
                "Use not bloqueio para obter True.",
                "Guarde o resultado em seguro.",
            ],
        }
    ],
}