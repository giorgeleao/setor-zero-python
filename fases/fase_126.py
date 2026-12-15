# -*- coding: utf-8 -*-
"""Fase 126 — Definir parâmetros padrão em funções para chamadas flexíveis."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "base": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com parâmetro padrão (ex.: def somar_bonus(v, bonus=10):) e chame com 1 argumento."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "base": 50}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sua função com parâmetro padrão passando também o segundo argumento e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 126,
    "titulo": "Parâmetro Padrão",
    "conceito_logica": "Usar valores default em parâmetros de função para simplificar chamadas",
    "boas_vindas_aria": "Fase 126: parâmetros padrão assumem um valor automático quando não são informados na chamada.",
    "missoes": [
        {
            "titulo": "Criar função com bônus padrão e chamar com 1 valor",
            "objetivo": "Defina aplicar_bonus(valor, bonus=10) retornando valor + bonus, chame com base e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar bonus=10 na assinatura da função torna esse argumento opcional na chamada."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique o bônus padrão 10 sobre base = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acrescimo(x, extra=5):\n    return x + extra\n\nprint(acrescimo(20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função com padrão, chame com base e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chamada com parâmetro padrão funcionou! Energia atual: {energia}.",
            "dicas": ["Defina bonus=10 no parâmetro e chame passando apenas base."],
        },
        {
            "titulo": "Sobrescrever parâmetro padrão na chamada",
            "objetivo": "Chame sua função passando base e 25 e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando você informa o segundo argumento na chamada, ele substitui o valor padrão."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora aplique um bônus de 25 sobre base = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acrescimo(x, extra=5):\n    return x + extra\n\nprint(acrescimo(20, 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame sua função com base e 25 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Parâmetro padrão sobrescrito com sucesso! Energia atual: {energia}.",
            "dicas": ["Passe base e 25 como argumentos na chamada da função."],
        },
    ],
}