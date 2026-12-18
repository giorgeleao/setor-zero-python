# -*- coding: utf-8 -*-
"""Fase 474 — Verificar ausência de sobreposição com isdisjoint()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "bloqueados": {"N9", "N10"},
        "liberados": {"N1", "N2", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba bloqueados.isdisjoint(liberados) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "bloqueados": {"N9", "N10"},
        "liberados": {"N1", "N2", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(bloqueados | liberados) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 474,
    "titulo": "Isolamento de Nodos",
    "conceito_logica": "Confirmar conjuntos disjuntos com .isdisjoint()",
    "boas_vindas_aria": "Fase 474: isdisjoint() garante que nenhum nodo bloqueado entrou na fila liberada.",
    "missoes": [
        {
            "titulo": "Confirmar que bloqueados e liberados não têm interseção",
            "objetivo": "Use print(bloqueados.isdisjoint(liberados)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .isdisjoint() retorna True quando dois conjuntos não compartilham elementos."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se bloqueados e liberados estão isolados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X"}\nb = {"Y"}\nprint(a.isdisjoint(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba bloqueados.isdisjoint(liberados) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Isolamento confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(bloqueados.isdisjoint(liberados))."],
        },
        {
            "titulo": "Exibir o total de nodos somando bloqueados e liberados",
            "objetivo": "Use print(len(bloqueados | liberados)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em conjuntos disjuntos, len(a | b) equivale à soma dos tamanhos."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos distintos existem na união."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X"}\nb = {"Y"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(bloqueados | liberados) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de nodos exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(bloqueados | liberados))."],
        },
    ],
}
