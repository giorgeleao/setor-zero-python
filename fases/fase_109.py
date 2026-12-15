# -*- coding: utf-8 -*-
"""Fase 109 — Calcular fatias de página a partir de pagina e tamanho_pagina."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": ["I0", "I1", "I2", "I3", "I4", "I5"],
        "pagina": 2,
        "tamanho": 2,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule inicio = (pagina - 1) * tamanho, fatie itens[inicio:inicio + tamanho] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": ["I0", "I1", "I2", "I3", "I4", "I5"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função paginar(lista, pagina, tamanho) que retorne a fatia e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 109,
    "titulo": "Janela de Paginação",
    "conceito_logica": "Calcular índices de paginação com (pagina - 1) * tamanho",
    "boas_vindas_aria": "Fase 109: paginação de tabelas usa uma fórmula simples de fatiamento.",
    "missoes": [
        {
            "titulo": "Extrair página 2 de itens",
            "objetivo": "Calcule inicio = (pagina - 1) * tamanho e imprima itens[inicio:inicio + tamanho] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Para páginas numeradas a partir de 1, o índice inicial é (pagina - 1) * tamanho e o final é inicio + tamanho."]},
                {"titulo": "História e contexto", "paragrafos": ["Com pagina = 2 e tamanho = 2, pegue os itens correspondentes da lista itens."]},
                {"titulo": "Exemplo neutro", "exemplo": 'arr = ["a", "b", "c", "d"]\np = 2\ntam = 2\nini = (p - 1) * tam\nprint(arr[ini:ini + tam])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule inicio e exiba itens[inicio:inicio + tamanho] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Página extraída com sucesso! Energia atual: {energia}.",
            "dicas": ["Use inicio = (pagina - 1) * tamanho e fatie itens[inicio:inicio + tamanho]."],
        },
        {
            "titulo": "Encapsular paginação em função",
            "objetivo": "Defina paginar(lista, pagina, tamanho) retornando a fatia, chame para página 3 e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Transformar a fórmula de paginação em função permite navegar por qualquer página da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie paginar(lista, pagina, tamanho) e consulte a página 3 de tamanho 2 em itens."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def pegar_pagina(seq, pag, tam):\n    ini = (pag - 1) * tam\n    return seq[ini:ini + tam]\n\nprint(pegar_pagina([1, 2, 3, 4], 2, 2))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina paginar(lista, pagina, tamanho), chame para página 3 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Função de paginação pronta! Energia atual: {energia}.",
            "dicas": ["Retorne lista[inicio:inicio + tamanho] dentro de def paginar(lista, pagina, tamanho):."],
        },
    ],
}