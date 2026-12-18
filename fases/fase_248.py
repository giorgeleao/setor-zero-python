# -*- coding: utf-8 -*-
"""Fase 248 — Limitar valores a um teto máximo com min(x, teto)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "potencia": 135, "teto": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina limitar_teto(val, teto) retornando min(val, teto), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [60, 120, 90, 150],
        "teto": 100,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [min(x, teto) for x in leituras] com print() para limitar cada leitura ao teto."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 248,
    "titulo": "Teto de Segurança",
    "conceito_logica": "Aplicar limite superior usando min(valor, teto) em valores isolados e listas",
    "boas_vindas_aria": "Fase 248: min(valor, teto) impede que um número ultrapasse o teto permitido.",
    "missoes": [
        {
            "titulo": "Criar limitar_teto(val, teto) retornando min(val, teto)",
            "objetivo": "Defina limitar_teto(val, teto) retornando min(val, teto), chame com potencia e teto e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função min(val, teto) devolve val quando val <= teto, ou teto quando val passa do limite."]},
                {"titulo": "História e contexto", "paragrafos": ["Limite potencia = 135 ao teto = 100 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def tope(n, max_v):\n    return min(n, max_v)\n\nprint(tope(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina limitar_teto(val, teto), chame com potencia e teto e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Potência limitada ao teto por função! Energia atual: {energia}.",
            "dicas": ["Retorne min(val, teto) e chame print(limitar_teto(potencia, teto))."],
        },
        {
            "titulo": "Limitar cada item de leituras ao teto (100) com compreensão",
            "objetivo": "Use print([min(x, teto) for x in leituras]) para exibir a lista limitada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar min(x, teto) dentro de uma compreensão de lista limita todos os valores de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique teto = 100 a cada leitura de leituras = [60, 120, 90, 150]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [20, 50, 35]\nprint([min(x, 30) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [min(x, teto) for x in leituras] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista limitada ao teto exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([min(x, teto) for x in leituras])."],
        },
    ],
}
