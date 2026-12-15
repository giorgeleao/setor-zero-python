# -*- coding: utf-8 -*-
"""Fase 108 — Dividir chave e valor de textos com .partition() ou .split(':', 1)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "linha": "SETOR:NORTE:ATIVO"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida linha no primeiro ':' usando .split(':', 1) ou .partition(':') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pares": ["A=10", "B=20", "C=30"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta pares em um dicionário (ex.: {k: int(v) ...}) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 108,
    "titulo": "Parser de Chave-Valor",
    "conceito_logica": "Quebrar strings estruturadas no primeiro separador e montar dicionários",
    "boas_vindas_aria": "Fase 108: .split(sep, 1) quebra apenas na primeira ocorrência, preservando o restante.",
    "missoes": [
        {
            "titulo": "Separar prefixo e conteúdo no primeiro ':'",
            "objetivo": "Use linha.split(\":\", 1) (ou linha.partition(\":\")) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar 1 como segundo argumento em .split(':', 1) limita a quebra a no máximo uma divisão."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos linha = \"SETOR:NORTE:ATIVO\". Separe a primeira etiqueta do restante."]},
                {"titulo": "Exemplo neutro", "exemplo": 'msg = "TAG:X:Y"\nprint(msg.split(":", 1))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Divida linha no primeiro ':' e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Linha separada no primeiro delimitador! Energia atual: {energia}.",
            "dicas": ["Use linha.split(\":\", 1) dentro de print()."],
        },
        {
            "titulo": "Transformar lista 'CHAVE=VALOR' em dicionário",
            "objetivo": "Percorra pares = [\"A=10\", \"B=20\", \"C=30\"], separe em '=' e monte um dicionário com valores int; exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir cada item com .split('=') e converter o valor com int() transforma textos de configuração em dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta a lista pares em um dicionário com chaves de texto e valores numéricos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["X=1", "Y=2"]\nd = {}\nfor it in itens:\n    k, v = it.split("=")\n    d[k] = int(v)\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte o dicionário a partir de pares e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Dicionário extraído dos pares! Energia atual: {energia}.",
            "dicas": ["Use k, v = item.split(\"=\") e atribua d[k] = int(v)."],
        },
    ],
}