# -*- coding: utf-8 -*-
"""Fase 341 — Validar lote inteiro com all() e limiar mínimo."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [72, 85, 68, 91], "minimo": 60}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique all(s >= minimo for s in sinais) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [72, 85, 68, 91], "minimo": 60}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(sinais) >= minimo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 341,
    "titulo": "Quórum Mínimo",
    "conceito_logica": "Confirmar piso de todo o lote usando all() e min()",
    "boas_vindas_aria": "Fase 341: all(s >= minimo for s in sinais) garante que nenhum sinal falhou.",
    "missoes": [
        {
            "titulo": "Validar se todos os sinais atingem minimo (60) com all()",
            "objetivo": "Use print(all(s >= minimo for s in sinais)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão all(s >= minimo for s in sinais) só retorna True se todos os itens atenderem ao piso."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se sinais = [72, 85, 68, 91] respeita minimo = 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 15, 20]\nprint(all(x >= 10 for x in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(s >= minimo for s in sinais) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lote validado com all()! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(s >= minimo for s in sinais))."],
        },
        {
            "titulo": "Confirmar piso via min(sinais) >= minimo",
            "objetivo": "Use print(min(sinais) >= minimo) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o menor valor da lista com minimo é uma forma direta de checar o piso."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se o menor sinal ainda está acima de 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 15, 20]\nprint(min(xs) >= 10)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(sinais) >= minimo usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Piso verificado com min()! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(sinais) >= minimo)."],
        },
    ],
}
