# -*- coding: utf-8 -*-
"""Fase 461 — Padronizar separadores de registro com str.replace()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": ["C10;N1;OK", "C10;N2;OK", "C10;N3;ERR"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [l.replace(';', ' | ') for l in linhas] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": ["C10;N1;OK", "C10;N2;OK", "C10;N3;ERR"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for l in linhas if l.endswith(';OK')) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 461,
    "titulo": "Formatação de Trilha",
    "conceito_logica": "Substituir delimitadores em lote com .replace() e auditar sufixos",
    "boas_vindas_aria": "Fase 461: trocar ';' por ' | ' deixa os logs da Cidade 10 mais legíveis.",
    "missoes": [
        {
            "titulo": "Substituir ';' por ' | ' em todas as linhas",
            "objetivo": "Use print([l.replace(\";\", \" | \") for l in linhas]) para exibir as linhas formatadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .replace(antigo, novo) padroniza delimitadores sem alterar a lista original."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta os separadores de linhas para ' | '."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A;1", "B;2"]\nprint([x.replace(";", " - ") for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [l.replace(\";\", \" | \") for l in linhas] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Delimitadores padronizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([l.replace(\";\", \" | \") for l in linhas])."],
        },
        {
            "titulo": "Contar quantas linhas terminam com ';OK'",
            "objetivo": "Use print(sum(1 for l in linhas if l.endswith(\";OK\"))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar sum() com .endswith() contabiliza registros aprovados de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas linhas de linhas encerram com ';OK'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A;OK", "B;ERR"]\nprint(sum(1 for x in xs if x.endswith(";OK")))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for l in linhas if l.endswith(\";OK\")) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Linhas OK contabilizadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for l in linhas if l.endswith(\";OK\")))."],
        },
    ],
}
