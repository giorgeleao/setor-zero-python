# -*- coding: utf-8 -*-
"""Fase 58 — Usar variável flag (True/False) para sinalizar ocorrências."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [12, 18, 95, 22]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma variável flag (ex.: achou = False) em um laço for e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [12, 18, 25, 22]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique com flag se existe algum valor > 80 em leituras e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 58,
    "titulo": "Sinalizador de Estado",
    "conceito_logica": "Controlar detecção de condições com variáveis flag booleanas",
    "boas_vindas_aria": "Fase 58: flags (variáveis True/False) ajudam a lembrar se algo aconteceu durante um laço.",
    "missoes": [
        {
            "titulo": "Detectar pico acima de 80 com flag",
            "objetivo": "Inicie flag = False, mude para True se encontrar valor > 80 em leituras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma flag começa em False antes do laço e vira True quando a condição procurada aparece."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista leituras tem [12, 18, 95, 22]. Sinalize se houve leitura acima de 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [3, 10, 4]\ntem_dez = False\nfor n in nums:\n    if n == 10:\n        tem_dez = True\nprint(tem_dez)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use uma flag para detectar valor > 80 em leituras e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Flag de detecção avaliada! Energia atual: {energia}.",
            "dicas": ["Comece com pico = False antes do for e faça pico = True dentro do if."],
        },
        {
            "titulo": "Testar flag quando não há ocorrência",
            "objetivo": "Use a mesma lógica de flag para leituras = [12, 18, 25, 22] (> 80) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando nenhum item satisfaz a condição, a flag permanece False ao final do laço."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora leituras não tem valores acima de 80. Confirme o estado da flag."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [1, 2, 3]\nachou = False\nfor n in nums:\n    if n > 50:\n        achou = True\nprint(achou)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Avalie se há valor > 80 em leituras com flag e mostre com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Estado negativo confirmado! Energia atual: {energia}.",
            "dicas": ["Imprima a variável flag após o término do laço for."],
        },
    ],
}