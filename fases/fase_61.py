# -*- coding: utf-8 -*-
"""Fase 61 — Desempacotar sobras com * e aceitar vários argumentos com *args."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacote": ["Cabecalho", 10, 20, 30, "Fim"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use desempacotamento com * (ex.: inicio, *meio, fim = pacote) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [5, 10, 15]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com *args (ex.: def somar_tudo(*args):), chame-a e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 61,
    "titulo": "Fluxo Variável",
    "conceito_logica": "Capturar múltiplos itens com * no desempacotamento e *args em funções",
    "boas_vindas_aria": "Fase 61: * e *args ajudam quando a quantidade de itens ou argumentos pode variar.",
    "missoes": [
        {
            "titulo": "Separar início, meio e fim com *",
            "objetivo": "Faça inicio, *meio, fim = pacote e exiba meio com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar * antes de uma variável no desempacotamento recolhe todos os elementos intermediários em uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista pacote tem [\"Cabecalho\", 10, 20, 30, \"Fim\"]. Separe o miolo numérico."]},
                {"titulo": "Exemplo neutro", "exemplo": "seq = [1, 2, 3, 4]\na, *centro, z = seq\nprint(centro)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote pacote em inicio, *meio, fim e mostre meio com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Miolo do pacote isolado! Energia atual: {energia}.",
            "dicas": ["Use *meio para agrupar os elementos entre o primeiro e o último."],
        },
        {
            "titulo": "Criar função com *args",
            "objetivo": "Defina uma função usando *args, chame com números e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em def somar(*numeros):, o parâmetro com * recebe quantos argumentos forem passados na chamada."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie uma função flexível que some qualquer quantidade de valores enviados."]},
                {"titulo": "Exemplo neutro", "exemplo": "def total(*itens):\n    return sum(itens)\n\nprint(total(2, 4, 6))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina uma função com *args, chame com valores e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Função *args executada! Energia atual: {energia}.",
            "dicas": ["Dentro da função, args funciona como uma tupla de argumentos."],
        },
    ],
}