# -*- coding: utf-8 -*-
"""Fase 226 — Testar condições em listas com any() e all()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [50, 60, 55, 70], "minimo": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se todos os níveis são >= minimo com all(n >= minimo for n in niveis) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [50, 60, 55, 70], "alerta": 65}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se algum nível está >= alerta com any(n >= alerta for n in niveis) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 226,
    "titulo": "Condição Coletiva",
    "conceito_logica": "Verificar condições sobre todos ou algum elemento com all() e any()",
    "boas_vindas_aria": "Fase 226: all() exige que todos passem no teste; any() basta que pelo menos um passe.",
    "missoes": [
        {
            "titulo": "Verificar se todos em niveis são >= minimo (50) com all()",
            "objetivo": "Use print(all(n >= minimo for n in niveis)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão all(n >= minimo for n in niveis) retorna True apenas se cada elemento atender a n >= minimo."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se todos os itens de niveis = [50, 60, 55, 70] estão com valor >= minimo = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 20, 15]\nprint(all(x >= 10 for x in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(n >= minimo for n in niveis) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Teste coletivo com all() concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(n >= minimo for n in niveis))."],
        },
        {
            "titulo": "Verificar se algum item em niveis está >= alerta (65) com any()",
            "objetivo": "Use print(any(n >= alerta for n in niveis)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão any(n >= alerta for n in niveis) retorna True assim que encontra ao menos um valor >= alerta."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se há algum valor em niveis que atinja alerta = 65."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 20, 15]\nprint(any(x >= 20 for x in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(n >= alerta for n in niveis) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Teste de existência com any() concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(n >= alerta for n in niveis))."],
        },
    ],
}
