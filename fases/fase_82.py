# -*- coding: utf-8 -*-
"""Fase 82 — Contar repetições exatas em listas e textos com .count()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": ["OK", "FALHA", "OK", "OK", "FALHA"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use sinais.count('OK') (ou 'FALHA') e exiba a contagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "mensagem": "pulso-ok-pulso-ok-alerta"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use mensagem.count('pulso') e exiba quantas vezes aparece com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 82,
    "titulo": "Frequência Direta",
    "conceito_logica": "Contar ocorrências com o método .count() em listas e strings",
    "boas_vindas_aria": "Fase 82: .count() conta direto quantas vezes um item ou trecho aparece.",
    "missoes": [
        {
            "titulo": "Contar 'OK' na lista sinais com .count()",
            "objetivo": "Use print(sinais.count(\"OK\")) para mostrar quantas vezes \"OK\" aparece.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método lista.count(valor) devolve quantas vezes valor aparece na lista."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista sinais tem [\"OK\", \"FALHA\", \"OK\", \"OK\", \"FALHA\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cores = ["azul", "verde", "azul"]\nprint(cores.count("azul"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use sinais.count(\"OK\") e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Contagem em lista concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sinais.count(\"OK\"))."],
        },
        {
            "titulo": "Contar 'pulso' na string mensagem com .count()",
            "objetivo": "Use print(mensagem.count(\"pulso\")) para contar ocorrências no texto.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em strings, texto.count(trecho) conta quantas vezes trecho ocorre no texto."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável mensagem é \"pulso-ok-pulso-ok-alerta\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'texto = "tic-tac-tic"\nprint(texto.count("tic"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use mensagem.count(\"pulso\") e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem em texto concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(mensagem.count(\"pulso\"))."],
        },
    ],
}