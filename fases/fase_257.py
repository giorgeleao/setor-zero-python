# -*- coding: utf-8 -*-
"""Fase 257 — Arredondar números decimais com round(valor, casas)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "soma": 125, "qtd": 3}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule round(soma / qtd, 2) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "taxa": 0.87654}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba round(taxa * 100, 1) com print() para mostrar o percentual com 1 casa decimal."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 257,
    "titulo": "Precisão Decimal",
    "conceito_logica": "Controlar casas decimais em médias e percentuais usando round()",
    "boas_vindas_aria": "Fase 257: round(valor, casas) deixa relatórios numéricos legíveis sem excesso de decimais.",
    "missoes": [
        {
            "titulo": "Arredondar média soma / qtd para 2 casas decimais",
            "objetivo": "Use print(round(soma / qtd, 2)) para exibir a média arredondada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O segundo argumento de round(valor, 2) limita o resultado a duas casas decimais."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de soma = 125 por qtd = 3 arredondada para 2 casas."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(round(10 / 3, 2))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(soma / qtd, 2) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média arredondada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(soma / qtd, 2))."],
        },
        {
            "titulo": "Exibir taxa * 100 arredondada para 1 casa decimal",
            "objetivo": "Use print(round(taxa * 100, 1)) para exibir o percentual.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar taxa por 100 converte fração em percentual; round(..., 1) ajusta a precisão."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta taxa = 0.87654 para percentual com 1 casa decimal."]},
                {"titulo": "Exemplo neutro", "exemplo": "p = 0.456\nprint(round(p * 100, 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(taxa * 100, 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Percentual arredondado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(taxa * 100, 1))."],
        },
    ],
}
