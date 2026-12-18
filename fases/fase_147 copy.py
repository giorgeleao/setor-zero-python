# -*- coding: utf-8 -*-
"""Fase 147 — Inverter condições com not e validar estados bloqueados."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bloqueado": False, "carga": 70}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use 'not bloqueado and carga > 50' (ou condição com not) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "flags": [True, False, True, False],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens em flags são False usando sum(1 for f in flags if not f) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 147,
    "titulo": "Operador NOT",
    "conceito_logica": "Negar valores booleanos com not em expressões e filtros",
    "boas_vindas_aria": "Fase 147: not bloqueado deixa a regra mais clara do que escrever bloqueado == False.",
    "missoes": [
        {
            "titulo": "Checar liberação com not bloqueado and carga > 50",
            "objetivo": "Use print(not bloqueado and carga > 50) para testar a condição de operação.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador not inverte um booleano: not False vira True."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos bloqueado = False e carga = 70. Verifique se o canal está livre e acima de 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "pausado = False\nnivel = 40\nprint(not pausado and nivel > 20)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba not bloqueado and carga > 50 usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Condição com not avaliada! Energia atual: {energia}.",
            "dicas": ["Escreva print(not bloqueado and carga > 50)."],
        },
        {
            "titulo": "Contar quantos valores de flags são False com not f",
            "objetivo": "Use print(sum(1 for f in flags if not f)) para contar os falsos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar if not f dentro de um gerador seleciona apenas os elementos falsos."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos valores em flags = [True, False, True, False] são False."]},
                {"titulo": "Exemplo neutro", "exemplo": "bs = [True, False, False]\nprint(sum(1 for b in bs if not b))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte os itens falsos de flags com not f e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de flags falsas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for f in flags if not f))."],
        },
    ],
}