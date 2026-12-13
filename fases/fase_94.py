# -*- coding: utf-8 -*-
"""Fase 94 — Cidade 02: Malha Conectada | Conceito: laço while com limite de saldo/tentativas."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    saldo = env.get("saldo_ciclo")
    if tem_while and isinstance(saldo, (int, float)) and not isinstance(saldo, bool) and saldo >= 20:
        return None
    if not tem_while:
        return "Use um laço while para acumular saldo_ciclo até atingir a meta."
    return "A variável saldo_ciclo precisa ser >= 20 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 94,
    "titulo": "Meta de Saldo com while",
    "conceito_logica": "Acumulação controlada em while até atingir saldo alvo",
    "boas_vindas_aria": "Na Fase 94 você usa while para somar repasses até alcançar o saldo mínimo do ciclo.",
    "missoes": [
        {
            "titulo": "Atingir saldo_ciclo >= 20 com while",
            "objetivo": "Use while para elevar saldo_ciclo até pelo menos 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Acumular com while",
                    "paragrafos": [
                        "Quando não sabemos de antemão quantos passos serão necessários, o while continua até a meta ser atingida.",
                        "A condição do while deve continuar verdadeira enquanto o saldo for menor que o alvo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Comece com saldo_ciclo = 0, use while e some até saldo_ciclo >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use while no código."],
                ["Saldo final", "saldo_ciclo deve ser >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Saldo do ciclo atingido! Energia atual: {energia}.",
            "dicas": [
                "Inicie saldo_ciclo = 0.",
                "Use while saldo_ciclo < 20: e dentro faça saldo_ciclo += 5.",
                "Quando saldo_ciclo chega a 20, o laço para.",
            ],
        }
    ],
}