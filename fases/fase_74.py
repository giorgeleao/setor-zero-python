# -*- coding: utf-8 -*-
"""Fase 74 — Montar listas filtradas com acumulador .append()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [20, 75, 40, 90, 15]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma lista vazia, adicione com .append() os valores >= 50 de cargas e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [20, 75, 40, 90, 15]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a quantidade de itens filtrados com len(...) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 74,
    "titulo": "Seleção por Acúmulo",
    "conceito_logica": "Construir listas filtradas passo a passo com lista vazia e .append()",
    "boas_vindas_aria": "Fase 74: começar com uma lista vazia [] e usar .append() deixa cada passo bem visível.",
    "missoes": [
        {
            "titulo": "Coletar cargas >= 50 em nova lista",
            "objetivo": "Inicie altas = [], percorra cargas, faça altas.append(c) se c >= 50 e exiba print(altas).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Criar uma lista vazia antes do for e usar .append() dentro do if monta uma nova lista apenas com os itens aprovados."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista cargas tem [20, 75, 40, 90, 15]. Separe os valores a partir de 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [3, 12, 7, 20]\nmaiores = []\nfor v in vals:\n    if v >= 10:\n        maiores.append(v)\nprint(maiores)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte a lista de cargas >= 50 com .append() e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista filtrada construída! Energia atual: {energia}.",
            "dicas": ["Crie altas = [] antes do laço e use altas.append(c) dentro do if."],
        },
        {
            "titulo": "Informar tamanho da seleção filtrada",
            "objetivo": "Filtre cargas >= 50 em uma lista e exiba quantos itens ela tem com print(len(...)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois de montar uma lista filtrada, len(lista) diz quantos elementos passaram no critério."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas cargas de cargas são >= 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [3, 12, 20]\nres = [v for v in vals if v >= 10]\nprint(len(res))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre cargas >= 50 e exiba a quantidade com print(len(...))."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade filtrada exibida! Energia atual: {energia}.",
            "dicas": ["Passe a lista filtrada dentro de len(...) e exiba com print()."],
        },
    ],
}