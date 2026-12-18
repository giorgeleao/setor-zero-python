# -*- coding: utf-8 -*-
"""Fase 155 — Retornar um dicionário resumo a partir de uma função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [20, 40, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne um dicionário com 'qtd' e 'total' de uma lista e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [20, 40, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sua função de resumo com leituras e exiba o valor de 'total' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 155,
    "titulo": "Resumo em Dicionário",
    "conceito_logica": "Estruturar o retorno de funções como dicionário com chaves nomeadas",
    "boas_vindas_aria": "Fase 155: retornar um dicionário deixa cada métrica identificada por nome claro.",
    "missoes": [
        {
            "titulo": "Retornar dicionário com 'qtd' e 'total' em função",
            "objetivo": "Defina resumir(xs) retornando {\"qtd\": len(xs), \"total\": sum(xs)}, chame com leituras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar um dicionário permite devolver vários indicadores nomeados sem depender de ordem de posição."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere um resumo com \"qtd\" e \"total\" para leituras = [20, 40, 60]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def metricas(nums):\n    return {"n": len(nums), "soma": sum(nums)}\n\nprint(metricas([5, 15]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina resumir(xs), chame com leituras e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Resumo em dicionário retornado! Energia atual: {energia}.",
            "dicas": ["Retorne {\"qtd\": len(xs), \"total\": sum(xs)} dentro da função e imprima a chamada."],
        },
        {
            "titulo": "Ler chave 'total' do dicionário retornado pela função",
            "objetivo": "Faça res = resumir(leituras) e exiba print(res[\"total\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Guardar o dicionário retornado em uma variável facilita acessar qualquer campo específico pelo nome."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia apenas o \"total\" do resumo gerado para leituras."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def metricas(nums):\n    return {"soma": sum(nums)}\n\nout = metricas([5, 15])\nprint(out["soma"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame resumir(leituras) e exiba a chave \"total\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Campo 'total' extraído do resumo! Energia atual: {energia}.",
            "dicas": ["Guarde o retorno em res e chame print(res[\"total\"])."],
        },
    ],
}
