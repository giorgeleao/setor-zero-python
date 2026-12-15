# -*- coding: utf-8 -*-
"""Fase 84 — Montar mensagens formatadas com f-strings e expressões internas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Norte", "consumo": 45, "capacidade": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma f-string exibindo setor e o percentual ou proporção de consumo/capacidade com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Norte", "consumo": 45, "capacidade": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a sobra (capacidade - consumo) dentro de uma f-string e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 84,
    "titulo": "Relatório Dinâmico",
    "conceito_logica": "Inserir cálculos e variáveis dentro de f-strings",
    "boas_vindas_aria": "Fase 84: dentro das chaves {} de uma f-string você pode colocar variáveis e expressões.",
    "missoes": [
        {
            "titulo": "Montar status com setor e uso relativo",
            "objetivo": "Use f\"{setor}: {consumo}/{capacidade}\" (ou similar) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["F-strings aceitam várias variáveis no mesmo texto, deixando mensagens claras e dinâmicas."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos setor = \"Norte\", consumo = 45 e capacidade = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": 'zona = "Leste"\natual = 20\ntotal = 50\nprint(f"{zona}: {atual}/{total}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte uma f-string com setor, consumo e capacidade e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Status dinâmico montado! Energia atual: {energia}.",
            "dicas": ["Coloque o f antes das aspas e use {} ao redor de cada variável."],
        },
        {
            "titulo": "Calcular sobra dentro da f-string",
            "objetivo": "Use {capacidade - consumo} dentro de uma f-string e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Você pode escrever operações aritméticas diretamente dentro das chaves {} de uma f-string."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quanta capacidade ainda resta subtraindo consumo de capacidade."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cap = 80\nuso = 30\nprint(f"Resta: {cap - uso}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use {capacidade - consumo} em uma f-string e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sobra calculada na f-string! Energia atual: {energia}.",
            "dicas": ["Escreva {capacidade - consumo} dentro das chaves da f-string."],
        },
    ],
}