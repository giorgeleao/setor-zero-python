# -*- coding: utf-8 -*-
"""Fase 174 — Classificar cada item de uma lista com expressão condicional."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [30, 85, 50, 95]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Classifique cada nível com ['ALTO' if n >= 70 else 'NORMAL' for n in niveis] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [30, 85, 50, 95]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens em niveis recebem 'ALTO' (n >= 70) usando sum(...) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 174,
    "titulo": "Rótulo por Faixa",
    "conceito_logica": "Transformar cada elemento com 'A if cond else B' dentro de list comprehension",
    "boas_vindas_aria": "Fase 174: colocar if/else antes do 'for' rotula cada item sem descartar nenhum elemento.",
    "missoes": [
        {
            "titulo": "Rotular cada item de niveis como 'ALTO' ou 'NORMAL'",
            "objetivo": "Use print([\"ALTO\" if n >= 70 else \"NORMAL\" for n in niveis]) para exibir os rótulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando o if/else vem antes do for na list comprehension, ele transforma cada item em um rótulo."]},
                {"titulo": "História e contexto", "paragrafos": ["Em niveis = [30, 85, 50, 95], rotule valores >= 70 como \"ALTO\" e os demais como \"NORMAL\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [10, 40, 25]\nprint(["OK" if x >= 20 else "BAIXO" for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [\"ALTO\" if n >= 70 else \"NORMAL\" for n in niveis] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista rotulada por faixa! Energia atual: {energia}.",
            "dicas": ["Escreva print([\"ALTO\" if n >= 70 else \"NORMAL\" for n in niveis])."],
        },
        {
            "titulo": "Contar quantos itens de niveis são 'ALTO' (n >= 70)",
            "objetivo": "Use print(sum(1 for n in niveis if n >= 70)) para contar os itens altos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada n que atende a n >= 70 conta quantos itens entraram na faixa alta."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos valores em niveis estão com n >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 40, 25]\nprint(sum(1 for x in xs if x >= 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for n in niveis if n >= 70) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de itens 'ALTO' concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for n in niveis if n >= 70))."],
        },
    ],
}
