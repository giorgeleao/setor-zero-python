# -*- coding: utf-8 -*-
"""Fase 170 — Checkpoint intermediário da Cidade 04."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [20, 50, 80, 40],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os valores > 45 em leituras e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["C1", "C2"],
        "valores": [100, 150],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário combinando chaves e valores com dict(zip(chaves, valores)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total": 250, "meta": 220}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 170,
    "titulo": "Base Operacional 04",
    "conceito_logica": "Integrar filtragem de lista, construção de dicionário com zip e função de meta",
    "boas_vindas_aria": "Fase 170: checkpoint intermediário da Cidade 04! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Filtrar leituras maiores que 45",
            "objetivo": "Use print([x for x in leituras if x > 45]) para exibir os valores acima de 45.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["List comprehension com condição seleciona apenas os elementos que superam o corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre de leituras = [20, 50, 80, 40] apenas os números maiores que 45."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 15, 25]\nprint([x for x in xs if x > 10])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in leituras if x > 45] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leituras filtradas com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in leituras if x > 45])."],
        },
        {
            "titulo": "Criar dicionário de chaves e valores com dict(zip(...))",
            "objetivo": "Use print(dict(zip(chaves, valores))) para montar o dicionário.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar dict() e zip(chaves, valores) cria um dicionário direto de duas listas paralelas."]},
                {"titulo": "História e contexto", "paragrafos": ["Associe chaves = [\"C1\", \"C2\"] aos valores = [100, 150]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["a", "b"]\nvs = [1, 2]\nprint(dict(zip(ks, vs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba dict(zip(chaves, valores)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Dicionário criado com dict(zip(...))! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(zip(chaves, valores)))."],
        },
        {
            "titulo": "Validar meta do checkpoint com função",
            "objetivo": "Defina uma função que compare total >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a regra reutilizável e clara."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total = 250 e meta = 220, verifique se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(80, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Base Operacional 04 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total >= meta e chame print(...) com o retorno."],
        },
    ],
}
