# -*- coding: utf-8 -*-
"""Fase 161 — Criar dicionários padronizados com chaves fixas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nome": "Nó Alfa", "valor": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte um dicionário com as chaves 'nome' e 'valor' e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 40), ("N2", 60)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta pares em dicionário com dict(pares) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 161,
    "titulo": "Pacote Padronizado",
    "conceito_logica": "Estruturar dados em dicionários e converter sequências de pares com dict()",
    "boas_vindas_aria": "Fase 161: usar chaves padronizadas mantém cada registro previsível em toda a Cidade 04.",
    "missoes": [
        {
            "titulo": "Montar dicionário com chaves 'nome' e 'valor'",
            "objetivo": "Crie reg = {\"nome\": nome, \"valor\": valor} e exiba reg com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Associar variáveis a chaves fixas em um dicionário organiza dados relacionados em um único objeto."]},
                {"titulo": "História e contexto", "paragrafos": ["Empacote nome = \"Nó Alfa\" e valor = 85 em um dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'rot = "X1"\npts = 15\ndado = {"rot": rot, "pts": pts}\nprint(dado)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie reg com \"nome\" e \"valor\" e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pacote padronizado criado! Energia atual: {energia}.",
            "dicas": ["Crie {\"nome\": nome, \"valor\": valor} e chame print()."],
        },
        {
            "titulo": "Converter lista de tuplas pares em dicionário com dict()",
            "objetivo": "Use print(dict(pares)) para transformar os pares em dicionário.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função dict() converte uma sequência de pares (chave, valor) diretamente em dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta pares = [(\"N1\", 40), (\"N2\", 60)] em um dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [("a", 1), ("b", 2)]\nprint(dict(itens))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba dict(pares) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pares convertidos em dicionário! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(pares))."],
        },
    ],
}
