# -*- coding: utf-8 -*-
"""Fase 322 — Limitar valores a um teto máximo com min(x, teto)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "potencia": 135, "teto": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina limitar_teto(val, teto) retornando min(val, teto), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "potencias": [80, 120, 150, 90], "teto": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [min(p, teto) for p in potencias] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 322,
    "titulo": "Teto de Segurança",
    "conceito_logica": "Aplicar limite superior com min(val, teto) em valores e listas",
    "boas_vindas_aria": "Fase 322: min(val, teto) impede que leituras acima do limite sobrecarreguem o circuito.",
    "missoes": [
        {
            "titulo": "Criar limitar_teto(val, teto) e aplicar em potencia (135)",
            "objetivo": "Defina limitar_teto(val, teto) retornando min(val, teto), chame com potencia, teto e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função min(val, teto) reduz val para teto sempre que val ultrapassar o máximo permitido."]},
                {"titulo": "História e contexto", "paragrafos": ["Limite potencia = 135 ao teto = 100 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def teto_seguro(n, lim):\n    return min(n, lim)\n\nprint(teto_seguro(95, 60))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina limitar_teto(val, teto), chame com potencia, teto e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Teto aplicado por função! Energia atual: {energia}.",
            "dicas": ["Retorne min(val, teto) e chame print(limitar_teto(potencia, teto))."],
        },
        {
            "titulo": "Aplicar teto (100) a todas as potencias com compreensão",
            "objetivo": "Use print([min(p, teto) for p in potencias]) para exibir a lista limitada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar min(p, teto) na compreensão normaliza todo o lote de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Ajuste potencias = [80, 120, 150, 90] para respeitar teto = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [40, 90, 75]\nprint([min(x, 60) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [min(p, teto) for p in potencias] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista limitada ao teto exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([min(p, teto) for p in potencias])."],
        },
    ],
}
