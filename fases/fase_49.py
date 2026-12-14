# -*- coding: utf-8 -*-
"""Fase 49 — Construir um pipeline de limpeza, filtro e soma."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "brutos": [" 40 ", "85", " -10 ", "60"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta os textos de brutos em inteiros e exiba a lista limpa com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "brutos": [" 40 ", "85", " -10 ", "60"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta brutos para int, ignore valores negativos e exiba a soma dos válidos com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 49,
    "titulo": "Pipeline de Dados",
    "conceito_logica": "Encadear limpeza (.strip), conversão (int), filtro e soma",
    "boas_vindas_aria": "Fase 49: estamos a um passo do núcleo final da Cidade 01!",
    "missoes": [
        {
            "titulo": "Converter textos limpos para inteiros",
            "objetivo": "Use [int(x.strip()) for x in brutos] e exiba a lista de números com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dados reais chegam como strings com espaços; int(texto.strip()) limpa e converte para número."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista brutos contém [\" 40 \", \"85\", \" -10 \", \"60\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'raw = [" 10 ", "20"]\nnums = [int(v.strip()) for v in raw]\nprint(nums)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Converta brutos para uma lista de inteiros e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dados convertidos! Energia atual: {energia}.",
            "dicas": ["Use [int(x.strip()) for x in brutos] dentro de print()."],
        },
        {
            "titulo": "Filtrar positivos e somar o resultado",
            "objetivo": "Converta brutos para int, filtre > 0 e exiba a soma com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear conversão, filtro (n > 0) e agregação (sum) forma um pipeline completo."]},
                {"titulo": "História e contexto", "paragrafos": ["Descarte o valor negativo (-10) de brutos e some apenas os números positivos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'raw = ["5", "-2", "15"]\nvalidos = [int(x) for x in raw if int(x) > 0]\nprint(sum(validos))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule a soma dos valores positivos de brutos e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pipeline executado com sucesso! Energia atual: {energia}.",
            "dicas": ["Converta cada item com int(x.strip()), mantenha os > 0 e use sum()."],
        },
    ],
}