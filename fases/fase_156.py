# -*- coding: utf-8 -*-
"""Fase 156 — Combinar pertinência (in) com operadores lógicos and e or."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setor": "Norte",
        "permitidos": ["Norte", "Leste"],
        "ativo": True,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique 'setor in permitidos and ativo' e exiba o booleano com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setor": "Sul",
        "permitidos": ["Norte", "Leste"],
        "emergencia": True,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique 'setor in permitidos or emergencia' e exiba o booleano com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 156,
    "titulo": "Regra Composta",
    "conceito_logica": "Juntar testes de pertinência (in) com and e or em expressões lógicas",
    "boas_vindas_aria": "Fase 156: combinar 'in' com 'and' ou 'or' expressa regras operacionais completas em uma linha.",
    "missoes": [
        {
            "titulo": "Checar setor in permitidos and ativo",
            "objetivo": "Use print(setor in permitidos and ativo) para avaliar a permissão ativa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com and, ambos os lados — estar na lista permitidos e ter ativo verdadeiro — precisam ser verdadeiros."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos setor = \"Norte\", permitidos = [\"Norte\", \"Leste\"] e ativo = True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'zona = "A"\nalvos = ["A", "B"]\nligado = True\nprint(zona in alvos and ligado)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba setor in permitidos and ativo usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Regra com 'and' avaliada! Energia atual: {energia}.",
            "dicas": ["Escreva print(setor in permitidos and ativo)."],
        },
        {
            "titulo": "Checar setor in permitidos or emergencia",
            "objetivo": "Use print(setor in permitidos or emergencia) para avaliar liberação por emergência.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com or, basta uma das condições ser verdadeira para o resultado final ser True."]},
                {"titulo": "História e contexto", "paragrafos": ["Mesmo que setor = \"Sul\" não esteja em permitidos, emergencia = True pode liberar."]},
                {"titulo": "Exemplo neutro", "exemplo": 'zona = "C"\nalvos = ["A", "B"]\nurgente = True\nprint(zona in alvos or urgente)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba setor in permitidos or emergencia usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Regra com 'or' avaliada! Energia atual: {energia}.",
            "dicas": ["Escreva print(setor in permitidos or emergencia)."],
        },
    ],
}
