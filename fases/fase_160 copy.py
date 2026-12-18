# -*- coding: utf-8 -*-
"""Fase 160 — Primeiro checkpoint da Cidade 04: integrar dicionários, filtros e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": {
            "M1": 65,
            "M2": 95,
            "M3": 50,
        },
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os módulos com valor >= 60 usando {k: v for k, v in modulos.items() if v >= 60} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": {
            "M1": 65,
            "M2": 95,
            "M3": 50,
        },
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule e exiba a soma de todos os valores de modulos com sum(modulos.values()) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "soma_modulos": 210, "meta": 200}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare soma_modulos >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 160,
    "titulo": "Posto Avançado 04",
    "conceito_logica": "Integrar filtragem de dicionário, soma de valores e validação por função",
    "boas_vindas_aria": "Fase 160: primeiro checkpoint da Cidade 04! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Filtrar módulos de modulos com valor >= 60",
            "objetivo": "Use print({k: v for k, v in modulos.items() if v >= 60}) para exibir os módulos aprovados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension com .items() e condição seleciona apenas as entradas que atendem ao critério."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe de modulos = {\"M1\": 65, \"M2\": 95, \"M3\": 50} os que têm valor >= 60."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30}\nprint({k: v for k, v in d.items() if v >= 20})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in modulos.items() if v >= 60} com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Módulos filtrados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in modulos.items() if v >= 60})."],
        },
        {
            "titulo": "Somar valores de modulos com .values()",
            "objetivo": "Use print(sum(modulos.values())) para exibir a soma total dos módulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método dic.values() retorna a visão dos valores para somar direto com sum()."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de todos os valores em modulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30}\nprint(sum(d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(modulos.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos módulos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(modulos.values()))."],
        },
        {
            "titulo": "Validar meta do posto com função",
            "objetivo": "Defina uma função que compare soma_modulos >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna o código reutilizável em outras etapas."]},
                {"titulo": "História e contexto", "paragrafos": ["Com soma_modulos = 210 e meta = 200, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(120, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com soma_modulos e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto Avançado 04 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare soma_modulos >= meta e exiba com print()."],
        },
    ],
}
