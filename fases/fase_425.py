# -*- coding: utf-8 -*-
"""Fase 425 — Converter segundos em formato mm:ss em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "segundos": 135}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina formatar_duracao(seg) retornando f'{seg//60:02d}:{seg%60:02d}', chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "segundos": 135}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba segundos // 60 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 425,
    "titulo": "Relógio de Ciclo",
    "conceito_logica": "Usar // e % com formatação :02d para converter segundos em mm:ss",
    "boas_vindas_aria": "Fase 425: formatar_duracao() transforma segundos brutos em minutos e segundos.",
    "missoes": [
        {
            "titulo": "Criar formatar_duracao(seg) e formatar 135 segundos",
            "objetivo": "Defina formatar_duracao(seg) retornando f\"{seg // 60:02d}:{seg % 60:02d}\", chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Divisão inteira // 60 obtém os minutos e % 60 obtém os segundos restantes."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta segundos = 135 para o formato mm:ss."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def mmss(s):\n    return f"{s // 60:02d}:{s % 60:02d}"\n\nprint(mmss(75))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina formatar_duracao(seg), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Duração formatada! Energia atual: {energia}.",
            "dicas": ["Retorne f\"{seg // 60:02d}:{seg % 60:02d}\" e chame print(formatar_duracao(segundos))."],
        },
        {
            "titulo": "Exibir apenas os minutos inteiros com segundos // 60",
            "objetivo": "Use print(segundos // 60) para exibir os minutos completos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A divisão inteira por 60 mostra quantos ciclos completos de 1 minuto cabem."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantos minutos completos existem em segundos = 135."]},
                {"titulo": "Exemplo neutro", "exemplo": "s = 75\nprint(s // 60)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba segundos // 60 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Minutos completos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(segundos // 60)."],
        },
    ],
}
