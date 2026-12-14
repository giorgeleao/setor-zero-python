# -*- coding: utf-8 -*-
"""Fase 39 — Validar listas de condições com any() e all()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sensores_ok": [True, True, False]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use any(sensores_ok) ou all(sensores_ok) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [60, 75, 80]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique com all(c >= 50 for c in cargas) se todas as cargas são >= 50 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 39,
    "titulo": "Checagem Global",
    "conceito_logica": "Verificar grupos de condições com any() e all()",
    "boas_vindas_aria": "Fase 39: any() testa se pelo menos um item é verdadeiro; all() exige que todos sejam.",
    "missoes": [
        {
            "titulo": "Testar sensores com any() e all()",
            "objetivo": "Imprima any(sensores_ok) e/ou all(sensores_ok) usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["any(lista) devolve True se ao menos um elemento for verdadeiro; all(lista) devolve True só se todos forem."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista sensores_ok marca [True, True, False]."]},
                {"titulo": "Exemplo neutro", "exemplo": "flags = [True, False]\nprint(any(flags))\nprint(all(flags))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o resultado de any(sensores_ok) e all(sensores_ok) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Checagem booleana executada! Energia atual: {energia}.",
            "dicas": ["Chame print(any(sensores_ok)) e print(all(sensores_ok))."],
        },
        {
            "titulo": "Validar todas as cargas com all()",
            "objetivo": "Use print(all(c >= 50 for c in cargas)) para confirmar se todas atingiram 50.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Você pode colocar uma expressão geradora dentro de all() para validar todos os itens de uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todas as entradas de cargas = [60, 75, 80] são maiores ou iguais a 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "notas = [7, 8, 9]\nprint(all(n >= 6 for n in notas))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba com print() se todas as cargas são >= 50 usando all()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Todas as cargas validadas! Energia atual: {energia}.",
            "dicas": ["Use all(c >= 50 for c in cargas) dentro de print()."],
        },
    ],
}