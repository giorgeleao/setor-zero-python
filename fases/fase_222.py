# -*- coding: utf-8 -*-
"""Fase 222 — Percorrer dicionários com .items() e calcular totais."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": {"Norte": 12, "Sul": 18, "Leste": 10},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra unidades.items() com for k, v in unidades.items(): e exiba cada par com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": {"Norte": 12, "Sul": 18, "Leste": 10},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma dos valores de unidades.items() com sum(v for _, v in unidades.items()) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 222,
    "titulo": "Pares do Mapa",
    "conceito_logica": "Iterar sobre chave e valor de dicionários com .items() e agregar valores",
    "boas_vindas_aria": "Fase 222: .items() entrega chave e valor juntos, evitando buscas repetidas em d[chave].",
    "missoes": [
        {
            "titulo": "Percorrer unidades.items() e exibir cada chave e valor",
            "objetivo": "Use for reg, qtd in unidades.items(): e exiba print(reg, qtd).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .items() produz pares (chave, valor) que podem ser desempacotados diretamente no laço for."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba cada região e sua quantidade a partir de unidades = {\"Norte\": 12, \"Sul\": 18, \"Leste\": 10}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"A": 3, "B": 7}\nfor k, v in mapa.items():\n    print(k, v)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra unidades.items() e imprima cada par com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pares de unidades exibidos com .items()! Energia atual: {energia}.",
            "dicas": ["Use for reg, qtd in unidades.items(): e chame print(reg, qtd)."],
        },
        {
            "titulo": "Somar valores via unidades.items()",
            "objetivo": "Use print(sum(qtd for _, qtd in unidades.items())) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Extrair qtd em sum(qtd for _, qtd in unidades.items()) soma todos os valores do dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total de unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"A": 3, "B": 7}\nprint(sum(v for _, v in mapa.items()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(qtd for _, qtd in unidades.items()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de unidades calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(qtd for _, qtd in unidades.items()))."],
        },
    ],
}
