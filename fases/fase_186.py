# -*- coding: utf-8 -*-
"""Fase 186 — Percorrer e inverter sequências com reversed()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "passos": ["P1", "P2", "P3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a lista invertida com list(reversed(passos)) usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "passos": ["P1", "P2", "P3"]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use um laço 'for p in reversed(passos):' e imprima cada passo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 186,
    "titulo": "Fluxo Reverso",
    "conceito_logica": "Iterar ou gerar lista invertida com reversed() sem mutar a lista original",
    "boas_vindas_aria": "Fase 186: reversed() percorre do fim para o começo sem alterar a lista original.",
    "missoes": [
        {
            "titulo": "Gerar lista invertida de passos com list(reversed(passos))",
            "objetivo": "Use print(list(reversed(passos))) para exibir os passos na ordem inversa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função reversed() devolve um iterador na ordem inversa, e list() o converte em lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a ordem inversa de passos = [\"P1\", \"P2\", \"P3\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'seq = ["A", "B", "C"]\nprint(list(reversed(seq)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(reversed(passos)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista invertida com reversed() exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(reversed(passos)))."],
        },
        {
            "titulo": "Percorrer passos de trás para frente com for e reversed()",
            "objetivo": "Use for p in reversed(passos): e imprima p com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar reversed(passos) no laço for visita o último item primeiro até chegar ao início."]},
                {"titulo": "História e contexto", "paragrafos": ["Imprima cada item de passos em ordem inversa, um por linha."]},
                {"titulo": "Exemplo neutro", "exemplo": 'seq = ["A", "B", "C"]\nfor item in reversed(seq):\n    print(item)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use for p in reversed(passos): e imprima p com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Percurso reverso concluído! Energia atual: {energia}.",
            "dicas": ["Use for p in reversed(passos): e chame print(p)."],
        },
    ],
}
