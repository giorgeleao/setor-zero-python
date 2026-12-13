# -*- coding: utf-8 -*-
"""Fase 67 — Cidade 02: Malha Conectada | Conceito: encontrar o menor valor em sequência."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    menor = env.get("menor_latencia")
    if tem_if and isinstance(menor, (int, float)) and not isinstance(menor, bool) and 1 <= menor <= 10:
        return None
    if not tem_if:
        return "Use uma comparação com if para atualizar menor_latencia quando surgir um valor menor."
    return "A variável menor_latencia precisa ficar entre 1 e 10 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 67,
    "titulo": "Menor Latência da Rede",
    "conceito_logica": "Rastreamento de menor valor com comparação",
    "boas_vindas_aria": "Na Fase 67 você faz o oposto do recorde máximo: guarda o menor valor encontrado para buscar a menor latência.",
    "missoes": [
        {
            "titulo": "Registrar menor_latencia",
            "objetivo": "Use if para atualizar menor_latencia e deixe entre 1 e 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Menor valor",
                    "paragrafos": [
                        "Para achar o menor valor, começamos com uma referência alta e trocamos quando aparece um número menor.",
                        "É muito usado para encontrar menor tempo, menor custo ou menor erro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina menor_latencia, use if com comparação < e termine com menor_latencia entre 1 e 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Decisão", "Use if para comparar e atualizar o menor."],
                ["Resultado", "menor_latencia deve ficar entre 1 e 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Menor latência identificada! Energia atual: {energia}.",
            "dicas": [
                "Comece com menor_latencia = 30 e amostra = 5.",
                "Use if amostra < menor_latencia: e faça menor_latencia = amostra.",
                "Verifique se o valor final está entre 1 e 10.",
            ],
        }
    ],
}