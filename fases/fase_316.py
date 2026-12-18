# -*- coding: utf-8 -*-
"""Fase 316 — Numerar fatias de listas com enumerate() e slice."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": ["B0", "B1", "B2", "B3", "B4"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Fatie blocos[1:4] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": ["B0", "B1", "B2", "B3", "B4"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{i}:{b}' for i, b in enumerate(blocos[1:4], start=1)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 316,
    "titulo": "Janela Numerada",
    "conceito_logica": "Recortar janela com slice [1:4] e numerar itens com enumerate()",
    "boas_vindas_aria": "Fase 316: fatiar blocos[1:4] isola a janela central antes de numerar com enumerate().",
    "missoes": [
        {
            "titulo": "Recortar a janela central blocos[1:4]",
            "objetivo": "Use print(blocos[1:4]) para exibir os elementos da janela.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O fatiamento blocos[1:4] seleciona os índices 1, 2 e 3, excluindo o 4."]},
                {"titulo": "História e contexto", "paragrafos": ["Recorte a janela central de blocos = [\"B0\", \"B1\", \"B2\", \"B3\", \"B4\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X0", "X1", "X2", "X3"]\nprint(xs[1:3])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba blocos[1:4] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Janela central recortada! Energia atual: {energia}.",
            "dicas": ["Escreva print(blocos[1:4])."],
        },
        {
            "titulo": "Numerar a janela blocos[1:4] com enumerate(..., start=1)",
            "objetivo": "Use print([f\"{i}:{b}\" for i, b in enumerate(blocos[1:4], start=1)]) para exibir os rótulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar enumerate(..., start=1) sobre blocos[1:4] numera os itens da janela a partir de 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere rótulos \"i:b\" para a janela central."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X0", "X1", "X2", "X3"]\nprint([f"{i}:{v}" for i, v in enumerate(xs[1:3], start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [f\"{i}:{b}\" for i, b in enumerate(blocos[1:4], start=1)] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Janela numerada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i}:{b}\" for i, b in enumerate(blocos[1:4], start=1)])."],
        },
    ],
}
