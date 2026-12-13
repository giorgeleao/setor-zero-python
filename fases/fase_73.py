# -*- coding: utf-8 -*-
"""Fase 73 — Cidade 02: Malha Conectada | Conceito: controle de teto em laço while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    potencia = env.get("potencia")
    if tem_while and isinstance(potencia, (int, float)) and not isinstance(potencia, bool) and 30 <= potencia <= 100:
        return None
    if not tem_while:
        return "Use um laço while para elevar a potência até um teto seguro."
    return "Garanta que potencia termine entre 30 e 100."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 73,
    "titulo": "Teto de Potência com while",
    "conceito_logica": "Condição de parada e limite superior em while",
    "boas_vindas_aria": "Na Fase 73 você controla o limite superior de um laço while para não ultrapassar a faixa segura.",
    "missoes": [
        {
            "titulo": "Ajustar potencia até faixa segura",
            "objetivo": "Use while e deixe potencia entre 30 e 100.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Limite de parada",
                    "paragrafos": [
                        "Definir bem quando o while deve parar evita excessos e repetições desnecessárias.",
                        "Observe como a condição do while determina o valor final da variável.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use while para fazer potencia alcançar um valor entre 30 e 100.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Faixa final", "potencia deve ficar entre 30 e 100."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Teto de potência respeitado! Energia atual: {energia}.",
            "dicas": [
                "Comece com potencia = 0 e use while potencia < 40:.",
                "Dentro do laço, aumente potencia (ex.: potencia += 10).",
                "Ao parar em 40, o valor está entre 30 e 100.",
            ],
        }
    ],
}