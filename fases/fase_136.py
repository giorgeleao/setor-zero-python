# -*- coding: utf-8 -*-
"""Fase 136 — Encontrar registro de menor e maior valor com min() e max()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "kw": 90},
            {"id": "U2", "kw": 35},
            {"id": "U3", "kw": 70},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use min(unidades, key=lambda u: u['kw'])['id'] (ou similar) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "kw": 90},
            {"id": "U2", "kw": 35},
            {"id": "U3", "kw": 70},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a diferença entre o maior e o menor 'kw' em unidades e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 136,
    "titulo": "Extremos por Campo",
    "conceito_logica": "Localizar o menor e o maior registro por chave usando min/max com key=lambda",
    "boas_vindas_aria": "Fase 136: min() e max() com key=lambda acham o registro inteiro de menor ou maior valor.",
    "missoes": [
        {
            "titulo": "Descobrir ID da unidade com menor 'kw'",
            "objetivo": "Use menor = min(unidades, key=lambda u: u[\"kw\"]) e exiba print(menor[\"id\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Assim como max(..., key=lambda ...), min(..., key=lambda ...) encontra o dicionário de menor valor na chave escolhida."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista unidades traz \"U1\", \"U2\" e \"U3\". Descubra qual tem o menor \"kw\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cod": "A", "v": 15}, {"cod": "B", "v": 4}]\nmenor = min(itens, key=lambda i: i["v"])\nprint(menor["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Encontre a unidade de menor \"kw\" e imprima seu \"id\" com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Unidade de menor carga encontrada! Energia atual: {energia}.",
            "dicas": ["Use min(unidades, key=lambda u: u[\"kw\"]) e depois acesse [\"id\"]."],
        },
        {
            "titulo": "Calcular amplitude (maior kw menos menor kw)",
            "objetivo": "Use maior = max(unidades, key=lambda u: u[\"kw\"])[\"kw\"] e menor = min(unidades, key=lambda u: u[\"kw\"])[\"kw\"] e exiba maior - menor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A amplitude entre o máximo e o mínimo mostra a variação total entre extremos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a diferença entre o maior e o menor \"kw\" em unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"v": 15}, {"v": 4}]\nhi = max(itens, key=lambda i: i["v"])["v"]\nlo = min(itens, key=lambda i: i["v"])["v"]\nprint(hi - lo)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a diferença entre o maior e o menor \"kw\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Amplitude calculada com sucesso! Energia atual: {energia}.",
            "dicas": ["Subtraia o menor \"kw\" do maior \"kw\" e imprima com print()."],
        },
    ],
}