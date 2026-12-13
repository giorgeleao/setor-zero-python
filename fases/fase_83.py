# -*- coding: utf-8 -*-
"""Fase 83 — Cidade 02: Malha Conectada | Conceito: operador de diferença !=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_neq = any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.NotEq) for op in no.ops)
        for no in ast.walk(arvore)
    )
    alerta = env.get("desvio_detectado")
    if tem_neq and isinstance(alerta, bool) and alerta is True:
        return None
    if not tem_neq:
        return "Use o operador != para verificar se um valor é diferente do padrão esperado."
    return "A variável desvio_detectado precisa ficar True quando != for verdadeiro."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 83,
    "titulo": "Detecção de Desvio com !=",
    "conceito_logica": "Operador de diferença (!=) para identificar exceções",
    "boas_vindas_aria": "Na Fase 83 você usa != para saber quando uma leitura foge do valor esperado.",
    "missoes": [
        {
            "titulo": "Detectar desvio usando !=",
            "objetivo": "Use != em uma comparação e deixe desvio_detectado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferente (!=)",
                    "paragrafos": [
                        "Enquanto == testa se dois valores são iguais, != testa se eles são diferentes.",
                        "É muito útil para localizar valores fora do padrão.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Compare duas variáveis ou valores com != e defina desvio_detectado = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Inclua uma comparação usando !=."],
                ["Resultado", "desvio_detectado deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Desvio identificado com !=! Energia atual: {energia}.",
            "dicas": [
                "Defina padrao = 100 e leitura = 95.",
                "Use if leitura != padrao: e dentro escreva desvio_detectado = True.",
                "Como 95 é diferente de 100, a condição é verdadeira.",
            ],
        }
    ],
}