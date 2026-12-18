# -*- coding: utf-8 -*-
"""Fase 471 — Extrair e somar tokens numéricos de string com split()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacote": "10 20 30 40"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(int(x) for x in pacote.split()) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pacote": "10 20 30 40"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(pacote.split()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 471,
    "titulo": "Soma de Pacote",
    "conceito_logica": "Converter tokens de texto em inteiros com .split() e agregar com sum()",
    "boas_vindas_aria": "Fase 471: sum(int(x) for x in pacote.split()) consolida leituras enviadas em linha.",
    "missoes": [
        {
            "titulo": "Somar todos os inteiros contidos em pacote",
            "objetivo": "Use print(sum(int(x) for x in pacote.split())) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir com .split() e converter com int() permite somar valores em texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os números presentes em pacote = \"10 20 30 40\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "5 15 20"\nprint(sum(int(x) for x in s.split()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(int(x) for x in pacote.split()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pacote somado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(int(x) for x in pacote.split()))."],
        },
        {
            "titulo": "Contar quantos tokens existem em pacote",
            "objetivo": "Use print(len(pacote.split())) para exibir a quantidade de tokens.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre .split() confirma quantos campos vieram no pacote."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos tokens há em pacote."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "5 15 20"\nprint(len(s.split()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(pacote.split()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de tokens exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(pacote.split()))."],
        },
    ],
}
