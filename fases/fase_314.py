# -*- coding: utf-8 -*-
"""Fase 314 — Contar frequências de categorias com laço for e .get()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": ["OK", "ERRO", "OK", "OK", "ERRO"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte freq com dict e .get(e, 0) + 1 em um laço for, depois exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": ["OK", "ERRO", "OK", "OK", "ERRO"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte freq com .get(e, 0) + 1 e exiba freq['OK'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 314,
    "titulo": "Frequência de Eventos",
    "conceito_logica": "Contabilizar ocorrências por categoria em dicionário com .get(chave, 0)",
    "boas_vindas_aria": "Fase 314: freq[e] = freq.get(e, 0) + 1 cria um histograma simples em poucas linhas.",
    "missoes": [
        {
            "titulo": "Contar ocorrências de cada evento em dicionário freq",
            "objetivo": "Crie freq = {}, faça for e in eventos: freq[e] = freq.get(e, 0) + 1 e exiba print(freq).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar freq.get(e, 0) + 1 inicializa a contagem em 0 na primeira aparição e soma 1 a cada repetição."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas vezes \"OK\" e \"ERRO\" aparecem em eventos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "A"]\ncont = {}\nfor x in xs:\n    cont[x] = cont.get(x, 0) + 1\nprint(cont)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte freq no laço for e imprima freq com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Frequência de eventos calculada! Energia atual: {energia}.",
            "dicas": ["Crie freq = {}, atualize freq[e] = freq.get(e, 0) + 1 no laço e chame print(freq)."],
        },
        {
            "titulo": "Consultar a contagem de 'OK' no dicionário freq",
            "objetivo": "Monte freq com .get(e, 0) + 1 e exiba print(freq[\"OK\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após montar freq, consultar freq[\"OK\"] devolve diretamente o total de eventos OK."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantos eventos \"OK\" foram registrados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "A"]\ncont = {}\nfor x in xs:\n    cont[x] = cont.get(x, 0) + 1\nprint(cont["A"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte freq e imprima freq[\"OK\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de 'OK' exibida! Energia atual: {energia}.",
            "dicas": ["Monte freq no laço for e chame print(freq[\"OK\"])."],
        },
    ],
}
