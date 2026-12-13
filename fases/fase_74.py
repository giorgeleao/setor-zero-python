# -*- coding: utf-8 -*-
"""Fase 74 — Cidade 02: Malha Conectada | Conceito: contagem regressiva com -=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    tem_sub = any(
        (isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Sub))
        or (isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub))
        for no in ast.walk(arvore)
    )
    restante = env.get("contagem")
    if tem_while and tem_sub and isinstance(restante, (int, float)) and not isinstance(restante, bool) and restante <= 0:
        return None
    if not tem_while or not tem_sub:
        return "Use um laço while com subtração (- ou -=) para fazer contagem regressiva."
    return "Faça a variável contagem chegar a 0 ou menos ao final do laço."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 74,
    "titulo": "Contagem Regressiva de Sincronia",
    "conceito_logica": "Decremento e contagem regressiva até o fim",
    "boas_vindas_aria": "Na Fase 74 você faz uma contagem regressiva diminuindo o contador a cada passo até chegar a zero.",
    "missoes": [
        {
            "titulo": "Executar contagem regressiva até 0",
            "objetivo": "Inicie contagem > 0, use while com subtração e termine com contagem <= 0.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contagem regressiva",
                    "paragrafos": [
                        "Nem toda repetição sobe de 0 para cima: muitas contam regressivamente até chegar ao limite.",
                        "Lembre-se de usar > na condição do while para parar quando atingir 0.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie contagem = 5, use while contagem > 0: e reduza contagem até chegar a 0.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço e redução", "Use while e subtração (-= ou -)."],
                ["Resultado", "contagem deve terminar <= 0."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sincronia regressiva concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem = 5.",
                "Use while contagem > 0: e dentro escreva contagem -= 1.",
                "Quando contagem chega a 0, a condição contagem > 0 vira falsa e o laço encerra.",
            ],
        }
    ],
}