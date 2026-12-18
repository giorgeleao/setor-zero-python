# -*- coding: utf-8 -*-
"""Fase 414 — Verificar ausência de sobreposição com .isdisjoint()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reserva": {"R1", "R2"},
        "falhas": {"F1", "F2"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba reserva.isdisjoint(falhas) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reserva": {"R1", "R2"},
        "falhas": {"R2", "F2"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba reserva.isdisjoint(falhas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 414,
    "titulo": "Isolamento de Falhas",
    "conceito_logica": "Confirmar conjuntos sem elementos em comum usando .isdisjoint()",
    "boas_vindas_aria": "Fase 414: .isdisjoint() garante que a reserva não foi contaminada por falhas.",
    "missoes": [
        {
            "titulo": "Confirmar que reserva e falhas não compartilham nodos",
            "objetivo": "Use print(reserva.isdisjoint(falhas)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .isdisjoint() retorna True quando dois conjuntos não têm interseção."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se reserva e falhas são disjuntos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"A"}\nb = {"B"}\nprint(a.isdisjoint(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba reserva.isdisjoint(falhas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Isolamento confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(reserva.isdisjoint(falhas))."],
        },
        {
            "titulo": "Detectar sobreposição quando 'R2' aparece em falhas",
            "objetivo": "Use print(reserva.isdisjoint(falhas)) para exibir False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Qualquer elemento em comum faz .isdisjoint() retornar False."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme que reserva e falhas deixaram de ser disjuntos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"A", "B"}\nb = {"B", "C"}\nprint(a.isdisjoint(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba reserva.isdisjoint(falhas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sobreposição detectada! Energia atual: {energia}.",
            "dicas": ["Escreva print(reserva.isdisjoint(falhas))."],
        },
    ],
}
