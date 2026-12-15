# -*- coding: utf-8 -*-
"""Fase 80 — Desafio da Cidade 02: relatório completo com funções e filtros."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"nome": "M1", "kw": 50, "critico": False},
            {"nome": "M2", "kw": 95, "critico": True},
            {"nome": "M3", "kw": 80, "critico": True},
            {"nome": "M4", "kw": 40, "critico": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os módulos com critico == True e exiba os nomes ou quantidade com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"nome": "M1", "kw": 50, "critico": False},
            {"nome": "M2", "kw": 95, "critico": True},
            {"nome": "M3", "kw": 80, "critico": True},
            {"nome": "M4", "kw": 40, "critico": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma de 'kw' de todos os módulos em modulos e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "kw_total": 265, "limite_seguro": 250}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que avalie kw_total em relação a limite_seguro e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 80,
    "titulo": "Bastião da Cidade 02",
    "conceito_logica": "Integrar filtro por chave, agregação e função de avaliação",
    "boas_vindas_aria": "Fase 80: avançamos forte na Cidade 02! Conclua as 3 missões do Bastião.",
    "missoes": [
        {
            "titulo": "Listar módulos críticos",
            "objetivo": "Percorra modulos e imprima o \"nome\" daqueles onde m[\"critico\"] é True usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar registros por uma flag booleana ajuda a destacar pontos de atenção imediata."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista modulos mostra quais unidades estão marcadas como critico = True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"id": "A", "flag": True}, {"id": "B", "flag": False}]\nfor i in itens:\n    if i["flag"]:\n        print(i["id"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os \"nome\"s dos módulos críticos com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Módulos críticos listados! Energia atual: {energia}.",
            "dicas": ["Use if m[\"critico\"]: dentro do laço for m in modulos:."],
        },
        {
            "titulo": "Somar potência total dos módulos",
            "objetivo": "Use sum(m[\"kw\"] for m in modulos) e exiba o total com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Expressões geradoras dentro de sum() somam campos numéricos de coleções de forma direta."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total de \"kw\" somando todos os itens de modulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'objs = [{"v": 15}, {"v": 25}]\nprint(sum(o["v"] for o in objs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de \"kw\" de modulos usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Potência total somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(m[\"kw\"] for m in modulos))."],
        },
        {
            "titulo": "Avaliar limite seguro com função",
            "objetivo": "Crie uma função que compare kw_total e limite_seguro com if/else e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular comparações de limite em funções facilita manter regras claras em todo o sistema."]},
                {"titulo": "História e contexto", "paragrafos": ["Com kw_total = 265 e limite_seguro = 250, informe se houve sobrecarga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def verificar_limite(atual, lim):\n    if atual > lim:\n        return "Sobrecarga"\n    return "Estavel"\n\nprint(verificar_limite(120, 150))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com kw_total e limite_seguro e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Bastião da Cidade 02 concluído! Energia atual: {energia}.",
            "dicas": ["Defina def avaliar(atual, limite): e chame print(avaliar(kw_total, limite_seguro))."],
        },
    ],
}