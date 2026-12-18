# -*- coding: utf-8 -*-
"""Fase 446 — Validar prontidão global de lote com all()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "checks": [True, True, True]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba all(checks) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tensoes": [220, 224, 218], "minimo": 210}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba all(t >= minimo for t in tensoes) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 446,
    "titulo": "Quórum Completo",
    "conceito_logica": "Exigir que todas as condições sejam verdadeiras usando all()",
    "boas_vindas_aria": "Fase 446: all() só libera a operação quando todos os checks passam.",
    "missoes": [
        {
            "titulo": "Confirmar prontidão total de checks com all()",
            "objetivo": "Use print(all(checks)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função all() retorna True apenas se todos os elementos forem verdadeiros."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todos os itens de checks estão aprovados."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [True, True]\nprint(all(xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(checks) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Quórum completo confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(checks))."],
        },
        {
            "titulo": "Validar se todas as tensões estão >= minimo (210)",
            "objetivo": "Use print(all(t >= minimo for t in tensoes)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar all() com expressão geradora testa um critério em toda a lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se tensoes = [220, 224, 218] respeitam minimo = 210."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 12]\nprint(all(x >= 5 for x in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(t >= minimo for t in tensoes) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tensões validadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(t >= minimo for t in tensoes))."],
        },
    ],
}
