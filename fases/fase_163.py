# -*- coding: utf-8 -*-
"""Fase 163 — Cidade 04 | Conceito: condição com or no laço while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while_or = any(
        isinstance(no, ast.While)
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.Or)
        for no in ast.walk(arvore)
    )
    passos = env.get("ciclos_or")
    if tem_while_or and isinstance(passos, int) and not isinstance(passos, bool) and passos >= 3:
        return None
    if not tem_while_or:
        return "Coloque uma condição com or diretamente no while (ex.: while ciclos_or < 3 or extra < 2:)."
    return "A variável ciclos_or deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 163,
    "titulo": "Condição com or no while",
    "conceito_logica": "Critério de continuidade com or na linha do while",
    "boas_vindas_aria": "Na Fase 163 você usa or na condição do while para manter o ciclo ativo enquanto qualquer condição pedir.",
    "missoes": [
        {
            "titulo": "Usar or na condição do while e deixar ciclos_or >= 3",
            "objetivo": "Use while com or e faça ciclos_or atingir pelo menos 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: or no controle do while",
                    "paragrafos": [
                        "Quando o while tem or, ele continua rodando enquanto pelo menos uma das condições for verdadeira.",
                        "Garanta que as variáveis envolvidas avancem para que o laço não fique infinito.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis de controle, use while ... or ...: e deixe ciclos_or >= 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "while deve ter condição com or."],
                ["Contador", "ciclos_or inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Condição com or no while concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com ciclos_or = 0 e extra = 0.",
                "Use while ciclos_or < 3 or extra < 2:.",
                "Dentro do laço, faça ciclos_or += 1 e extra += 1.",
            ],
        }
    ],
}