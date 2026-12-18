# -*- coding: utf-8 -*-
"""Fase 448 — Formatar resumo numérico com f-string em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "C09", "media": 86.666}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina resumo(setor, media) retornando f'{setor}:{media:.1f}', chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "C09", "media": 86.666}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba round(media, 1) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 448,
    "titulo": "Síntese Formatada",
    "conceito_logica": "Formatar floats com :.1f em função e conferir round()",
    "boas_vindas_aria": "Fase 448: resumo() entrega o indicador da Cidade 09 pronto para o painel.",
    "missoes": [
        {
            "titulo": "Criar resumo(setor, media) e formatar com :.1f",
            "objetivo": "Defina resumo(setor, media) retornando f\"{setor}:{media:.1f}\", chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A especificação :.1f em f-string exibe números decimais com uma casa."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate setor = \"C09\" e media = 86.666 como resumo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def fmt(cod, val):\n    return f"{cod}:{val:.1f}"\n\nprint(fmt("S1", 12.34))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina resumo(setor, media), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Resumo formatado! Energia atual: {energia}.",
            "dicas": ["Retorne f\"{setor}:{media:.1f}\" e chame print(resumo(setor, media))."],
        },
        {
            "titulo": "Exibir media arredondada com round(media, 1)",
            "objetivo": "Use print(round(media, 1)) para exibir o valor arredondado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função round(media, 1) devolve o número arredondado para uso em cálculos."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre media arredondada para 1 casa decimal."]},
                {"titulo": "Exemplo neutro", "exemplo": "v = 12.34\nprint(round(v, 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(media, 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor arredondado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(media, 1))."],
        },
    ],
}
