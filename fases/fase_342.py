# -*- coding: utf-8 -*-
"""Fase 342 — Padronizar códigos numéricos com .zfill() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "numero_id": 7, "largura": 3}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina formatar_id(n, tam) retornando str(n).zfill(tam), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "ids": [1, 14, 305], "largura": 3}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [formatar_id(i, largura) for i in ids] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 342,
    "titulo": "Zero à Esquerda",
    "conceito_logica": "Padronizar largura numérica com .zfill() dentro de função reutilizável",
    "boas_vindas_aria": "Fase 342: formatar_id() alinha códigos numéricos com zeros à esquerda.",
    "missoes": [
        {
            "titulo": "Criar formatar_id(n, tam) e formatar numero_id (7)",
            "objetivo": "Defina formatar_id(n, tam) retornando str(n).zfill(tam), chame com numero_id, largura e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Converter n para string e chamar .zfill(tam) preenche com zeros à esquerda até atingir tam."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate numero_id = 7 com largura = 3."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pad(x, w):\n    return str(x).zfill(w)\n\nprint(pad(4, 3))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina formatar_id(n, tam), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "ID formatado com .zfill()! Energia atual: {energia}.",
            "dicas": ["Retorne str(n).zfill(tam) e chame print(formatar_id(numero_id, largura))."],
        },
        {
            "titulo": "Aplicar formatar_id(i, largura) em todos os ids",
            "objetivo": "Use print([formatar_id(i, largura) for i in ids]) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar formatar_id() na compreensão padroniza todos os identificadores de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize ids = [1, 14, 305] com largura = 3."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pad(x, w):\n    return str(x).zfill(w)\n\nxs = [2, 19]\nprint([pad(x, 3) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [formatar_id(i, largura) for i in ids] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de IDs padronizada! Energia atual: {energia}.",
            "dicas": ["Escreva print([formatar_id(i, largura) for i in ids])."],
        },
    ],
}
