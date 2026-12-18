# -*- coding: utf-8 -*-
"""Fase 217 — Usar função predicado (retorna bool) em compreensões de lista."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "numeros": [12, 25, 38, 41, 50]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função eh_par(n) retornando (n % 2 == 0) e exiba [n for n in numeros if eh_par(n)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "numeros": [12, 25, 38, 41, 50]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use eh_par(n) dentro de sum(1 for n in numeros if eh_par(n)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 217,
    "titulo": "Função Predicado",
    "conceito_logica": "Criar função booleana (predicado) e reutilizá-la em filtros e contagens",
    "boas_vindas_aria": "Fase 217: funções que retornam True ou False tornam filtros e contagens mais legíveis.",
    "missoes": [
        {
            "titulo": "Definir eh_par(n) e filtrar números pares de numeros",
            "objetivo": "Defina eh_par(n) retornando (n % 2 == 0) e exiba print([n for n in numeros if eh_par(n)]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função predicado retorna True ou False e pode ser chamada diretamente na cláusula if de uma compreensão."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre os números pares de numeros = [12, 25, 38, 41, 50] usando a função eh_par(n)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maior_dez(x):\n    return x > 10\n\nxs = [5, 12, 8, 20]\nprint([x for x in xs if maior_dez(x)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina eh_par(n) e imprima [n for n in numeros if eh_par(n)] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pares filtrados com função predicado! Energia atual: {energia}.",
            "dicas": ["Defina eh_par(n) retornando (n % 2 == 0) e chame print([n for n in numeros if eh_par(n)])."],
        },
        {
            "titulo": "Contar quantos números em numeros satisfazem eh_par(n)",
            "objetivo": "Use print(sum(1 for n in numeros if eh_par(n))) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reaproveitar eh_par(n) dentro de sum(1 for n in numeros if eh_par(n)) evita duplicar a condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos números em numeros são pares usando eh_par(n)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maior_dez(x):\n    return x > 10\n\nxs = [5, 12, 8, 20]\nprint(sum(1 for x in xs if maior_dez(x)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for n in numeros if eh_par(n)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem com função predicado concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for n in numeros if eh_par(n)))."],
        },
    ],
}
