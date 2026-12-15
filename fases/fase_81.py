# -*- coding: utf-8 -*-
"""Fase 81 — Passar chaves de dicionário como argumentos nomeados com **."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "params": {"base": 20, "extra": 15}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com parâmetros base e extra, chame com **params e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "params": {"base": 20, "extra": 15}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Mescle ou leia as chaves de params e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 81,
    "titulo": "Injeção de Parâmetros",
    "conceito_logica": "Expandir dicionários em chamadas de função usando **",
    "boas_vindas_aria": "Fase 81: usar ** antes de um dicionário envia cada chave e valor como argumento nomeado.",
    "missoes": [
        {
            "titulo": "Chamar função expandindo **params",
            "objetivo": "Crie def combinar(base, extra):, chame com **params e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar ** antes de um dicionário na chamada da função espalha suas chaves como argumentos nomeados."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos params = {\"base\": 20, \"extra\": 15} pronto para alimentar a função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar(a, b):\n    return a + b\n\nd = {\"a\": 4, \"b\": 6}\nprint(somar(**d))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, passe **params na chamada e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Parâmetros expandidos com **! Energia atual: {energia}.",
            "dicas": ["As chaves do dicionário devem bater com os nomes dos parâmetros da função."],
        },
        {
            "titulo": "Ler e combinar valores de params",
            "objetivo": "Calcule params[\"base\"] + params[\"extra\"] (ou similar) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar chaves diretamente em um dicionário de parâmetros permite combinar valores sem alterar o dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"base\" e \"extra\" de params para conferência rápida."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cfg = {"x": 3, "y": 7}\nprint(cfg["x"] + cfg["y"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some os valores de params e mostre o total com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Leitura direta confirmada! Energia atual: {energia}.",
            "dicas": ["Use params[\"base\"] + params[\"extra\"] dentro de print()."],
        },
    ],
}