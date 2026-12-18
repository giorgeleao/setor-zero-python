# -*- coding: utf-8 -*-
"""Fase 258 — Classificar faixas de risco usando if/elif/else em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nivel": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina classificar(n) com if/elif/else ('ALTO', 'MEDIO', 'BAIXO'), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [20, 65, 90]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Aplique classificar(n) a cada item de niveis com compreensão e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 258,
    "titulo": "Faixas de Risco",
    "conceito_logica": "Classificar valores em múltiplas faixas com if/elif/else dentro de função",
    "boas_vindas_aria": "Fase 258: if/elif/else separa faixas mutuamente exclusivas de forma clara e legível.",
    "missoes": [
        {
            "titulo": "Criar classificar(n) retornando 'ALTO', 'MEDIO' ou 'BAIXO'",
            "objetivo": "Defina classificar(n) (>= 80 -> 'ALTO', >= 50 -> 'MEDIO', senão 'BAIXO'), chame com nivel e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em cadeias if/elif/else, a primeira condição verdadeira define o retorno da função."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique nivel = 85 usando a função classificar(n)."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def faixa(x):\n    if x >= 70:\n        return "ALTO"\n    elif x >= 40:\n        return "MEDIO"\n    return "BAIXO"\n\nprint(faixa(55))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina classificar(n), chame com nivel e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nível classificado por faixa! Energia atual: {energia}.",
            "dicas": ["Teste n >= 80 ('ALTO'), elif n >= 50 ('MEDIO'), else 'BAIXO' e chame print(classificar(nivel))."],
        },
        {
            "titulo": "Classificar todos os itens de niveis usando classificar(n)",
            "objetivo": "Use print([classificar(n) for n in niveis]) para exibir as classificações.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar uma função de classificação dentro de uma compreensão aplica a mesma regra a toda a lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cada valor de niveis = [20, 65, 90]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def faixa(x):\n    return "ALTO" if x >= 70 else "BAIXO"\n\nxs = [30, 80]\nprint([faixa(x) for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [classificar(n) for n in niveis] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de classificações exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([classificar(n) for n in niveis])."],
        },
    ],
}
