# -*- coding: utf-8 -*-
"""Fase 77 — Descobrir a posição de um item em lista com .index()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "estacoes": ["E0", "E1", "E2", "E3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use estacoes.index('E2') (ou similar) e exiba o índice com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "estacoes": ["E0", "E1", "E2", "E3"], "alvo": "E3"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if alvo in estacoes: para exibir o índice de alvo com .index(alvo) via print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 77,
    "titulo": "Índice na Linha",
    "conceito_logica": "Encontrar a posição de um elemento com .index() e checar com in antes",
    "boas_vindas_aria": "Fase 77: .index() diz em qual posição o elemento está; testar com in antes evita erro.",
    "missoes": [
        {
            "titulo": "Descobrir posição de 'E2' com .index()",
            "objetivo": "Use print(estacoes.index(\"E2\")) para mostrar o índice de \"E2\".",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método lista.index(item) devolve o índice da primeira ocorrência de item na lista."]},
                {"titulo": "História e contexto", "paragrafos": ["A linha tem estacoes = [\"E0\", \"E1\", \"E2\", \"E3\"]. Localize a posição de \"E2\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'letras = ["a", "b", "c"]\nprint(letras.index("b"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o índice de \"E2\" em estacoes usando .index() e print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Posição encontrada com .index()! Energia atual: {energia}.",
            "dicas": ["Escreva print(estacoes.index(\"E2\"))."],
        },
        {
            "titulo": "Buscar alvo com segurança usando in + .index()",
            "objetivo": "Use if alvo in estacoes: para imprimir estacoes.index(alvo) com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Checar if item in lista: antes de chamar .index(item) é uma boa prática para evitar ValueError."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se alvo = \"E3\" está em estacoes e exiba seu índice."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["x", "y"]\nbusca = "y"\nif busca in nomes:\n    print(nomes.index(busca))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Verifique se alvo está em estacoes e imprima seu índice com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Busca segura concluída! Energia atual: {energia}.",
            "dicas": ["Use if alvo in estacoes: e dentro dele print(estacoes.index(alvo))."],
        },
    ],
}