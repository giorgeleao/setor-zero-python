# -*- coding: utf-8 -*-
"""Fase 56 — Combinar e atualizar dicionários em Python."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "padrao": {"canal": 1, "ativo": True},
        "override": {"canal": 5},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine padrao e override (ex.: padrao | override ou .update()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "padrao": {"canal": 1, "ativo": True},
        "override": {"canal": 5},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba as chaves ou valores combinados usando .keys(), .values() ou print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 56,
    "titulo": "Fusão de Configurações",
    "conceito_logica": "Mesclar dicionários e inspecionar chaves e valores",
    "boas_vindas_aria": "Fase 56: combinar configurações permite aplicar ajustes sobre um padrão.",
    "missoes": [
        {
            "titulo": "Mesclar padrao com override",
            "objetivo": "Use print(padrao | override) ou padrao.update(override) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com | (em Python 3.9+) ou .update(), você junta dois dicionários; as chaves do segundo sobrescrevem as do primeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique override sobre o dicionário padrao da Cidade 02."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd1 = {"a": 1, "b": 2}\nd2 = {"b": 9}\nprint(d1 | d2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Mescle padrao e override e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Configurações mescladas! Energia atual: {energia}.",
            "dicas": ["Use print(padrao | override) ou faça padrao.update(override) e print(padrao)."],
        },
        {
            "titulo": "Inspecionar chaves e valores",
            "objetivo": "Use print(list(padrao.keys())) e/ou print(list(padrao.values())).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Os métodos .keys() e .values() expõem respectivamente as chaves e os valores de um dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste as chaves ou valores de padrao para conferência."]},
                {"titulo": "Exemplo neutro", "exemplo": 'obj = {"x": 10, "y": 20}\nprint(list(obj.keys()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba as chaves ou valores de padrao usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Inspeção de chaves/valores concluída! Energia atual: {energia}.",
            "dicas": ["Use list(padrao.keys()) ou list(padrao.values()) dentro de print()."],
        },
    ],
}