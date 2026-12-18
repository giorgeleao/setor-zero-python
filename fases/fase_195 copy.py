# -*- coding: utf-8 -*-
"""Fase 195 — Definir parâmetros padrão em funções para casos comuns."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com parâmetro padrão (ex.: def somar_bonus(v, bonus=20):) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 100, "bonus_custom": 35}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sua função passando bonus_custom e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 195,
    "titulo": "Parâmetro Padrão",
    "conceito_logica": "Usar valores padrão em parâmetros de função para chamadas flexíveis",
    "boas_vindas_aria": "Fase 195: parâmetros padrão assumem um valor quando omitidos e aceitam sobrescrita quando informados.",
    "missoes": [
        {
            "titulo": "Criar somar_bonus(v, bonus=20) e chamar com valor",
            "objetivo": "Defina somar_bonus(v, bonus=20) retornando v + bonus, chame com valor e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Atribuir bonus=20 na assinatura da função define 20 como padrão caso o segundo argumento não seja passado."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique o bônus padrão de 20 sobre valor = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def com_extra(x, extra=5):\n    return x + extra\n\nprint(com_extra(10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina somar_bonus(v, bonus=20), chame com valor e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função com parâmetro padrão testada! Energia atual: {energia}.",
            "dicas": ["Retorne v + bonus na função e chame print(somar_bonus(valor))."],
        },
        {
            "titulo": "Sobrescrever o parâmetro padrão passando bonus_custom",
            "objetivo": "Chame somar_bonus(valor, bonus_custom) e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar o segundo argumento explicitamente substitui o valor padrão definido na função."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o resultado para valor = 100 usando bonus_custom = 35."]},
                {"titulo": "Exemplo neutro", "exemplo": "def com_extra(x, extra=5):\n    return x + extra\n\nprint(com_extra(10, 12))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame somar_bonus(valor, bonus_custom) e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Parâmetro padrão sobrescrito com sucesso! Energia atual: {energia}.",
            "dicas": ["Chame print(somar_bonus(valor, bonus_custom))."],
        },
    ],
}
