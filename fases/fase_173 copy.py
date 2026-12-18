# -*- coding: utf-8 -*-
"""Fase 173 — Calcular percentuais e arredondar com round()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "parcial": 37, "total": 80}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule o percentual arredondado com round((parcial / total) * 100, 1) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "parcial": 37, "total": 80}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Arredonde o percentual para inteiro com round((parcial / total) * 100) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 173,
    "titulo": "Percentual Preciso",
    "conceito_logica": "Calcular proporção percentual e controlar casas decimais com round()",
    "boas_vindas_aria": "Fase 173: round(valor, casas) deixa percentuais e métricas fáceis de ler nos painéis.",
    "missoes": [
        {
            "titulo": "Calcular percentual com 1 casa decimal usando round()",
            "objetivo": "Use print(round((parcial / total) * 100, 1)) para exibir o percentual.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar 1 como segundo argumento de round(num, 1) mantém apenas uma casa decimal."]},
                {"titulo": "História e contexto", "paragrafos": ["Com parcial = 37 e total = 80, calcule a porcentagem com uma casa decimal."]},
                {"titulo": "Exemplo neutro", "exemplo": "parte = 19\ntodo = 40\nprint(round((parte / todo) * 100, 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round((parcial / total) * 100, 1) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Percentual com 1 casa decimal calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(round((parcial / total) * 100, 1))."],
        },
        {
            "titulo": "Arredondar percentual para inteiro com round()",
            "objetivo": "Use print(round((parcial / total) * 100)) para exibir o inteiro arredondado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar round(valor) sem o segundo argumento arredonda para o inteiro mais próximo."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o percentual de parcial sobre total arredondado para inteiro."]},
                {"titulo": "Exemplo neutro", "exemplo": "parte = 19\ntodo = 40\nprint(round((parte / todo) * 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round((parcial / total) * 100) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Percentual inteiro exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(round((parcial / total) * 100))."],
        },
    ],
}
