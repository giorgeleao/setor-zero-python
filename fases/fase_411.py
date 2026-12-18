# -*- coding: utf-8 -*-
"""Fase 411 — Normalizar separadores de texto com .replace()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "rota": "N01;N02;N03"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba rota.replace(';', ' -> ') com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "rota": "N01;N02;N03"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba rota.replace(';', ',').split(',') com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 411,
    "titulo": "Padronizador de Rota",
    "conceito_logica": "Substituir delimitadores em strings com .replace() antes de exibir ou fatiar",
    "boas_vindas_aria": "Fase 411: .replace(';', ' -> ') torna o caminho de rota legível no painel.",
    "missoes": [
        {
            "titulo": "Trocar ';' por ' -> ' em rota",
            "objetivo": "Use print(rota.replace(\";\", \" -> \")) para exibir o caminho.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .replace(antigo, novo) devolve uma nova string sem alterar o original."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate rota = \"N01;N02;N03\" como seta de caminho."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "A;B"\nprint(s.replace(";", " -> "))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba rota.replace(\";\", \" -> \") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Caminho padronizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(rota.replace(\";\", \" -> \"))."],
        },
        {
            "titulo": "Converter rota em lista de nodos via .replace() e .split()",
            "objetivo": "Use print(rota.replace(\";\", \",\").split(\",\")) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .replace() e .split() uniformiza formatos mistos em listas."]},
                {"titulo": "História e contexto", "paragrafos": ["Transforme rota em lista de códigos de nodo."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "A;B"\nprint(s.replace(";", ",").split(","))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba rota.replace(\";\", \",\").split(\",\") usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de nodos gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(rota.replace(\";\", \",\").split(\",\"))."],
        },
    ],
}
