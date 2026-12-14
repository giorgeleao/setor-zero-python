# -*- coding: utf-8 -*-
"""Fase 40 — Desafio intermediário: processamento de registros e resumo."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [
            {"setor": "Norte", "kw": 40},
            {"setor": "Sul", "kw": 70},
            {"setor": "Leste", "kw": 50},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some o campo 'kw' de todos os dicionários em registros e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [
            {"setor": "Norte", "kw": 40},
            {"setor": "Sul", "kw": 70},
            {"setor": "Leste", "kw": 50},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia os nomes dos setores de registros e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_kw": 160, "limite": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que compare total_kw e limite e exiba o diagnóstico com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 40,
    "titulo": "Auditoria do Setor",
    "conceito_logica": "Consolidar agregação de dicionários, listas e funções",
    "boas_vindas_aria": "Fase 40: faltam apenas 10 fases para concluir a Cidade 01!",
    "missoes": [
        {
            "titulo": "Somar consumo de registros",
            "objetivo": "Some o valor de \"kw\" de todos os itens de registros e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Você pode somar campos específicos de uma lista de dicionários com sum(r[\"kw\"] for r in registros) ou com laço for."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista registros contém o consumo de cada setor."]},
                {"titulo": "Exemplo neutro", "exemplo": 'vendas = [{"v": 10}, {"v": 25}]\nprint(sum(x["v"] for x in vendas))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule o total de \"kw\" em registros e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Total auditado! Energia atual: {energia}.",
            "dicas": ["Use sum(r[\"kw\"] for r in registros) ou um acumulador no for."],
        },
        {
            "titulo": "Extrair lista de nomes dos setores",
            "objetivo": "Monte uma lista com [r[\"setor\"] for r in registros] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["List comprehension permite extrair rapidamente uma coluna/chave de uma lista de dicionários."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nomes de todos os setores presentes em registros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pessoas = [{"nome": "Ana"}, {"nome": "Bia"}]\nprint([p["nome"] for p in pessoas])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Extraia os valores de \"setor\" de registros e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Setores extraídos! Energia atual: {energia}.",
            "dicas": ["Use [r[\"setor\"] for r in registros] dentro de print()."],
        },
        {
            "titulo": "Emitir diagnóstico via função",
            "objetivo": "Crie uma função que compare total_kw e limite e exiba o status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Separar a regra de negócio em uma função deixa o diagnóstico reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_kw = 160 e limite = 150, informe se o consumo ultrapassou o limite."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def checar(val, lim):\n    return "Acima" if val > lim else "Normal"\n\nprint(checar(80, 100))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função de diagnóstico, chame-a com total_kw e limite e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Auditoria concluída! Energia atual: {energia}.",
            "dicas": ["Use def diagnosticar(t, l): e imprima o retorno."],
        },
    ],
}