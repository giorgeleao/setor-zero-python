# -*- coding: utf-8 -*-
"""Fase 252 — Definir parâmetros padrão em funções Python."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "base": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina bonus(valor, extra=10) retornando valor + extra, chame com base e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "base": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame bonus(base, 25) sobrescrevendo o padrão e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 252,
    "titulo": "Parâmetro Padrão",
    "conceito_logica": "Usar valor padrão em função para chamadas opcionais e explícitas",
    "boas_vindas_aria": "Fase 252: parâmetros padrão tornam a função flexível sem exigir repetir o mesmo argumento sempre.",
    "missoes": [
        {
            "titulo": "Criar bonus(valor, extra=10) e chamar com base (100)",
            "objetivo": "Defina bonus(valor, extra=10) retornando valor + extra, chame bonus(base) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando extra=10 é definido na assinatura, chamar bonus(base) usa 10 automaticamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total de base = 100 usando o bônus padrão de 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar_taxa(v, taxa=5):\n    return v + taxa\n\nprint(somar_taxa(40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina bonus(valor, extra=10), chame bonus(base) e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função com bônus padrão executada! Energia atual: {energia}.",
            "dicas": ["Retorne valor + extra e chame print(bonus(base))."],
        },
        {
            "titulo": "Chamar bonus(base, 25) informando extra explicitamente",
            "objetivo": "Use print(bonus(base, 25)) para exibir o resultado com bônus 25.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar o segundo argumento em bonus(base, 25) substitui o valor padrão 10 por 25."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique bônus de 25 sobre base = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar_taxa(v, taxa=5):\n    return v + taxa\n\nprint(somar_taxa(40, 12))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame bonus(base, 25) e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor padrão sobrescrito com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(bonus(base, 25))."],
        },
    ],
}
