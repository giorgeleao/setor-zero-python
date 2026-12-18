# -*- coding: utf-8 -*-
"""Fase 304 — Extrair conjuntos únicos normalizados com set comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tags": ["Rede", " REDE ", "dados", "Dados\n"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {t.strip().lower() for t in tags} e exiba sorted(...) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tags": ["Rede", " REDE ", "dados", "Dados\n"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len({t.strip().lower() for t in tags}) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 304,
    "titulo": "Tags Únicas",
    "conceito_logica": "Normalizar textos e remover duplicatas em uma etapa com set comprehension",
    "boas_vindas_aria": "Fase 304: {t.strip().lower() for t in tags} limpa bordas e elimina duplicatas ao mesmo tempo.",
    "missoes": [
        {
            "titulo": "Normalizar tags em conjunto único e exibir ordenadas",
            "objetivo": "Use print(sorted({t.strip().lower() for t in tags})) para exibir as tags únicas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chaves com expressão única {t.strip().lower() for t in tags} montam um conjunto sem duplicatas."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize tags = [\"Rede\", \" REDE \", \"dados\", \"Dados\\n\"] e ordene."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", " a "]\nprint(sorted({x.strip().lower() for x in xs}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted({t.strip().lower() for t in tags}) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tags únicas normalizadas e ordenadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted({t.strip().lower() for t in tags}))."],
        },
        {
            "titulo": "Contar quantas tags únicas existem após normalizar",
            "objetivo": "Use print(len({t.strip().lower() for t in tags})) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre o conjunto normalizado conta quantas categorias distintas restaram."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe o número de tags únicas em tags."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", " a "]\nprint(len({x.strip().lower() for x in xs}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len({t.strip().lower() for t in tags}) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de tags únicas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len({t.strip().lower() for t in tags}))."],
        },
    ],
}
