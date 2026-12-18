# -*- coding: utf-8 -*-
"""Fase 321 — Detectar leituras negativas com any()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "variacoes": [12, -5, 18, 4]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se há valor negativo com print(any(v < 0 for v in variacoes))."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "variacoes": [12, -5, 18, 4]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos valores são negativos com sum(1 for v in variacoes if v < 0) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 321,
    "titulo": "Alerta de Queda",
    "conceito_logica": "Detectar e contar valores negativos usando any() e compreensão geradora",
    "boas_vindas_aria": "Fase 321: any(v < 0 for v in variacoes) identifica quedas antes de propagar o lote.",
    "missoes": [
        {
            "titulo": "Detectar se há variação negativa com any()",
            "objetivo": "Use print(any(v < 0 for v in variacoes)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão any(v < 0 for v in variacoes) retorna True assim que encontra um valor abaixo de zero."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se variacoes = [12, -5, 18, 4] contém algum número negativo."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, -1, 7]\nprint(any(x < 0 for x in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(v < 0 for v in variacoes) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Detecção com any() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(v < 0 for v in variacoes))."],
        },
        {
            "titulo": "Contar quantos valores negativos existem em variacoes",
            "objetivo": "Use print(sum(1 for v in variacoes if v < 0)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada v < 0 contabiliza quantas quedas ocorreram no lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos valores de variacoes são menores que zero."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, -1, 7]\nprint(sum(1 for x in xs if x < 0))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for v in variacoes if v < 0) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de quedas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for v in variacoes if v < 0))."],
        },
    ],
}
