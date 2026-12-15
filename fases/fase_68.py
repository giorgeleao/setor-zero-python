# -*- coding: utf-8 -*-
"""Fase 68 — Criar cópias independentes de listas com .copy()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "original": [1, 2, 3]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma cópia com original.copy(), altere a cópia e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "original": [1, 2, 3]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Exiba tanto a cópia alterada quanto a lista original usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 68,
    "titulo": "Clone de Segurança",
    "conceito_logica": "Evitar alteração acidental de listas usando .copy()",
    "boas_vindas_aria": "Fase 68: fazer copia = lista altera apenas a referência; .copy() cria uma lista nova.",
    "missoes": [
        {
            "titulo": "Clonar lista e adicionar item na cópia",
            "objetivo": "Faça copia = original.copy(), use copia.append(4) e exiba copia com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .copy() cria uma nova lista independente para que alterações nela não afetem a original."]},
                {"titulo": "História e contexto", "paragrafos": ["Teste uma nova leitura em uma cópia de original = [1, 2, 3]."]},
                {"titulo": "Exemplo neutro", "exemplo": "base = [10, 20]\nnova = base.copy()\nnova.append(30)\nprint(nova)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use .copy(), adicione um elemento na cópia e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cópia independente criada! Energia atual: {energia}.",
            "dicas": ["Use original.copy() antes de chamar .append()."],
        },
        {
            "titulo": "Comparar cópia modificada e original intacta",
            "objetivo": "Altere uma cópia de original e exiba copia e original em linhas separadas com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Imprimir ambas as listas ajuda a verificar que a lista original permaneceu intacta."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a lista copiada modificada e a lista original preservada."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = [5, 6]\nb = a.copy()\nb.append(7)\nprint(b)\nprint(a)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Modifique uma cópia de original e exiba cópia e original com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Integridade da lista original confirmada! Energia atual: {energia}.",
            "dicas": ["Chame print() duas vezes: uma para a cópia e outra para original."],
        },
    ],
}