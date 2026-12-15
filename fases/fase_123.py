# -*- coding: utf-8 -*-
"""Fase 123 — Gerar nova lista excluindo valores indesejados sem mutar a original."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [0, 45, 0, 80, 60],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os valores diferentes de zero ([x for x in leituras if x != 0]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [0, 45, 0, 80, 60],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o tamanho original de leituras e o tamanho após remover zeros com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 123,
    "titulo": "Limpeza Sem Perda",
    "conceito_logica": "Criar nova lista filtrada preservando a coleção original intacta",
    "boas_vindas_aria": "Fase 123: criar uma lista limpa mantém o histórico original intacto para auditoria.",
    "missoes": [
        {
            "titulo": "Filtrar valores diferentes de zero em leituras",
            "objetivo": "Use [x for x in leituras if x != 0] e exiba a nova lista com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar com list comprehension produz uma nova lista sem alterar a lista original."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista leituras contém leituras zeradas [0, 45, 0, 80, 60]. Remova os zeros na nova lista."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 3, 0, 7]\nprint([x for x in xs if x != 0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre x != 0 em leituras e imprima a lista com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista filtrada sem mutação! Energia atual: {energia}.",
            "dicas": ["Use [x for x in leituras if x != 0] dentro de print()."],
        },
        {
            "titulo": "Comparar quantidade antes e depois da limpeza",
            "objetivo": "Crie validas = [x for x in leituras if x != 0] e exiba len(leituras) e len(validas) com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar len() antes e depois do filtro mostra quantos registros restaram após a limpeza."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira quantos itens existiam originalmente e quantos ficaram após remover zeros."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 3, 7]\nlimpa = [x for x in xs if x != 0]\nprint(len(xs), len(limpa))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule validas e exiba len(leituras) e len(validas) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Comparação de tamanhos concluída! Energia atual: {energia}.",
            "dicas": ["Guarde a lista filtrada em validas e imprima len(leituras), len(validas)."],
        },
    ],
}