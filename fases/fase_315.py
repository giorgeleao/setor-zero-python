# -*- coding: utf-8 -*-
"""Fase 315 — Selecionar o melhor registro por chave dentro de função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "candidatos": [
            {"nome": "Alfa", "pts": 65},
            {"nome": "Omega", "pts": 98},
            {"nome": "Delta", "pts": 81},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina melhor_nome(recs) retornando max(recs, key=lambda r: r['pts'])['nome'], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "candidatos": [
            {"nome": "Alfa", "pts": 65},
            {"nome": "Omega", "pts": 98},
            {"nome": "Delta", "pts": 81},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(candidatos, key=lambda r: r['pts'])['pts'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 315,
    "titulo": "Seleção do Líder",
    "conceito_logica": "Encapsular max(..., key=...) em função para extrair nome e score líder",
    "boas_vindas_aria": "Fase 315: melhor_nome() centraliza a escolha do registro com maior pontuação.",
    "missoes": [
        {
            "titulo": "Criar melhor_nome(recs) e aplicar em candidatos",
            "objetivo": "Defina melhor_nome(recs) retornando max(recs, key=lambda r: r[\"pts\"])[\"nome\"], chame com candidatos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular max(recs, key=lambda r: r[\"pts\"])[\"nome\"] devolve o nome do candidato líder."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra o nome do candidato com maior \"pts\" em candidatos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def lider(ls):\n    return max(ls, key=lambda x: x["v"])["n"]\n\nprint(lider([{"n": "A", "v": 10}, {"n": "B", "v": 30}]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina melhor_nome(recs), chame com candidatos e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Candidato líder identificado! Energia atual: {energia}.",
            "dicas": ["Retorne max(recs, key=lambda r: r[\"pts\"])[\"nome\"] e chame print(melhor_nome(candidatos))."],
        },
        {
            "titulo": "Exibir o maior 'pts' entre os candidatos",
            "objetivo": "Use print(max(candidatos, key=lambda r: r[\"pts\"])[\"pts\"]) para exibir o recorde.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar [\"pts\"] no dicionário retornado por max() revela a pontuação recorde."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a maior pontuação entre os candidatos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "A", "v": 10}, {"n": "B", "v": 30}]\nprint(max(ls, key=lambda x: x["v"])["v"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(candidatos, key=lambda r: r[\"pts\"])[\"pts\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pontuação recorde exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(candidatos, key=lambda r: r[\"pts\"])[\"pts\"])."],
        },
    ],
}
