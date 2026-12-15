# -*- coding: utf-8 -*-
"""Fase 122 — Combinar listas paralelas em registros estruturados."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["Linha 1", "Linha 2"],
        "cargas": [75, 110],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine nomes e cargas com zip() em uma lista de dicionários ou tuplas e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["Linha 1", "Linha 2"],
        "cargas": [75, 110],
    }


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra zip(nomes, cargas) com for e exiba cada nome e carga com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 122,
    "titulo": "Montagem de Tabela",
    "conceito_logica": "Unir listas relacionadas com zip() para montar registros estruturados",
    "boas_vindas_aria": "Fase 122: juntar listas com zip() transforma colunas soltas em linhas organizadas.",
    "missoes": [
        {
            "titulo": "Criar lista de dicionários a partir de nomes e cargas",
            "objetivo": "Use [{\"nome\": n, \"carga\": c} for n, c in zip(nomes, cargas)] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar zip() com dict comprehension transforma duas listas paralelas em uma lista de dicionários."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos nomes = [\"Linha 1\", \"Linha 2\"] e cargas = [75, 110]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'keys = ["A", "B"]\nvals = [1, 2]\nprint([{"k": k, "v": v} for k, v in zip(keys, vals)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte a lista de dicionários com zip(nomes, cargas) e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Registros estruturados criados! Energia atual: {energia}.",
            "dicas": ["Use [{\"nome\": n, \"carga\": c} for n, c in zip(nomes, cargas)] dentro de print()."],
        },
        {
            "titulo": "Exibir resumo linha a linha com zip()",
            "objetivo": "Use for nome, carga in zip(nomes, cargas): para imprimir cada par com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar sobre zip(lista1, lista2) permite formatar cada linha de saída com os dois valores juntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Imprima cada linha acompanhada de sua carga em MW."]},
                {"titulo": "Exemplo neutro", "exemplo": 'keys = ["A", "B"]\nvals = [1, 2]\nfor k, v in zip(keys, vals):\n    print(k, v)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra zip(nomes, cargas) e exiba nome e carga com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Resumo por linha exibido! Energia atual: {energia}.",
            "dicas": ["Use for nome, carga in zip(nomes, cargas): e print(nome, carga)."],
        },
    ],
}