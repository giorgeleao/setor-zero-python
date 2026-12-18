# -*- coding: utf-8 -*-
"""Fase 278 — Transformar e unir elementos textuais com .join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tokens": ["setor", "zero", "seis"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Una os tokens em maiúsculas com '-' usando '-'.join(t.upper() for t in tokens) e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tokens": ["setor", "zero", "seis"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una os tokens capitalizados com ' ' usando ' '.join(t.capitalize() for t in tokens) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 278,
    "titulo": "Composição Textual",
    "conceito_logica": "Transformar strings em gerador e unir com separador via .join()",
    "boas_vindas_aria": "Fase 278: .join() aceita expressões geradoras, permitindo formatar cada item antes de unir.",
    "missoes": [
        {
            "titulo": "Unir tokens em maiúsculas com '-' usando .join()",
            "objetivo": "Use print(\"-\".join(t.upper() for t in tokens)) para exibir o código.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão \"-\".join(t.upper() for t in tokens) converte cada token para maiúscula e os junta com hífen."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte o código de tokens = [\"setor\", \"zero\", \"seis\"] separado por \"-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["rio", "sul"]\nprint("-".join(x.upper() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \"-\".join(t.upper() for t in tokens) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Código em maiúsculas montado! Energia atual: {energia}.",
            "dicas": ["Escreva print(\"-\".join(t.upper() for t in tokens))."],
        },
        {
            "titulo": "Unir tokens capitalizados com espaço usando .join()",
            "objetivo": "Use print(\" \".join(t.capitalize() for t in tokens)) para exibir o título.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar .capitalize() deixa a primeira letra de cada token maiúscula antes de juntar por espaço."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate tokens como um título separado por espaços."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["rio", "sul"]\nprint(" ".join(x.capitalize() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" \".join(t.capitalize() for t in tokens) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Título capitalizado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" \".join(t.capitalize() for t in tokens))."],
        },
    ],
}
