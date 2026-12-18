# -*- coding: utf-8 -*-
"""Fase 344 — Filtrar pares (índice, valor) com enumerate() e condição."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leitura": [50, 95, 40, 88]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [(i, v) for i, v in enumerate(leitura) if v >= 85] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leitura": [50, 95, 40, 88]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([(i, v) for i, v in enumerate(leitura) if v >= 85]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 344,
    "titulo": "Picos Indexados",
    "conceito_logica": "Extrair tuplas (índice, valor) acima de um corte usando enumerate()",
    "boas_vindas_aria": "Fase 344: [(i, v) for i, v in enumerate(leitura) if v >= 85] localiza cada pico exato.",
    "missoes": [
        {
            "titulo": "Listar pares (i, v) de leitura com v >= 85",
            "objetivo": "Use print([(i, v) for i, v in enumerate(leitura) if v >= 85]) para exibir os pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar enumerate() com if v >= 85 guarda tanto a posição quanto o valor do pico."]},
                {"titulo": "História e contexto", "paragrafos": ["Localize os picos >= 85 em leitura = [50, 95, 40, 88]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 60, 20]\nprint([(i, v) for i, v in enumerate(xs) if v >= 50])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [(i, v) for i, v in enumerate(leitura) if v >= 85] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Picos indexados exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([(i, v) for i, v in enumerate(leitura) if v >= 85])."],
        },
        {
            "titulo": "Contar quantos picos >= 85 foram encontrados",
            "objetivo": "Use print(len([(i, v) for i, v in enumerate(leitura) if v >= 85])) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a lista de picos informa quantos eventos críticos ocorreram."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos picos >= 85 existem em leitura."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 60, 20]\nprint(len([(i, v) for i, v in enumerate(xs) if v >= 50]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([(i, v) for i, v in enumerate(leitura) if v >= 85]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de picos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([(i, v) for i, v in enumerate(leitura) if v >= 85]))."],
        },
    ],
}
