# -*- coding: utf-8 -*-
"""Fase 365 — Detectar duplicatas em listas com len(set(xs)) == len(xs)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "ids": ["N1", "N2", "N3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina sem_duplicatas(xs) retornando len(set(xs)) == len(xs), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "ids": ["N1", "N2", "N1"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sem_duplicatas(ids) com ids repetidos e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 365,
    "titulo": "Unicidade de IDs",
    "conceito_logica": "Verificar ausência de duplicatas comparando len(set(xs)) com len(xs)",
    "boas_vindas_aria": "Fase 365: sem_duplicatas() impede colisões de identificadores no lote.",
    "missoes": [
        {
            "titulo": "Criar sem_duplicatas(xs) e testar ids únicos",
            "objetivo": "Defina sem_duplicatas(xs) retornando len(set(xs)) == len(xs), chame com ids e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Se set(xs) tem o mesmo tamanho de xs, não há elementos repetidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se ids = [\"N1\", \"N2\", \"N3\"] não possui duplicatas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def unicos(ls):\n    return len(set(ls)) == len(ls)\n\nprint(unicos(["A", "B"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina sem_duplicatas(xs), chame com ids e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Unicidade confirmada! Energia atual: {energia}.",
            "dicas": ["Retorne len(set(xs)) == len(xs) e chame print(sem_duplicatas(ids))."],
        },
        {
            "titulo": "Testar sem_duplicatas(ids) quando há repetição",
            "objetivo": "Use print(sem_duplicatas(ids)) para exibir False no lote com repetição.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando há duplicata, set(xs) encolhe e a comparação retorna False."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme a detecção de duplicata em ids = [\"N1\", \"N2\", \"N1\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def unicos(ls):\n    return len(set(ls)) == len(ls)\n\nprint(unicos(["A", "B", "A"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sem_duplicatas(ids) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Duplicata detectada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sem_duplicatas(ids))."],
        },
    ],
}
