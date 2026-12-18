# -*- coding: utf-8 -*-
"""Fase 347 — Dividir listas CSV simples com .split(',') e .strip()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "csv": "N1, N2 , N3"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida e limpe com [x.strip() for x in csv.split(',')] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "csv": "N1, N2 , N3"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([x.strip() for x in csv.split(',')]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 347,
    "titulo": "Leitura CSV",
    "conceito_logica": "Separar campos por vírgula com .split(',') e aparar espaços com .strip()",
    "boas_vindas_aria": "Fase 347: .split(',') + .strip() transforma linhas CSV em listas prontas.",
    "missoes": [
        {
            "titulo": "Extrair campos limpos de csv ('N1, N2 , N3')",
            "objetivo": "Use print([x.strip() for x in csv.split(\",\")]) para exibir os campos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir por vírgula com .split(\",\") e aplicar .strip() remove espaços extras de cada campo."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta csv = \"N1, N2 , N3\" em lista limpa."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "a, b ,c"\nprint([x.strip() for x in s.split(",")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x.strip() for x in csv.split(\",\")] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Campos CSV extraídos! Energia atual: {energia}.",
            "dicas": ["Escreva print([x.strip() for x in csv.split(\",\")])."],
        },
        {
            "titulo": "Contar quantos campos existem em csv",
            "objetivo": "Use print(len([x.strip() for x in csv.split(\",\")])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre os campos limpos informa quantas colunas foram lidas."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos campos existem em csv."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "a, b ,c"\nprint(len([x.strip() for x in s.split(",")]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([x.strip() for x in csv.split(\",\")]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de campos CSV exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([x.strip() for x in csv.split(\",\")]))."],
        },
    ],
}
