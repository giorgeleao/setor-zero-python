# -*- coding: utf-8 -*-
"""Fase 475 — Calcular valor após desconto percentual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "custo": 200, "desc_pct": 15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina aplicar_desconto(valor, pct) retornando valor * (1 - pct / 100), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "custo": 200, "desc_pct": 15}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba custo * (desc_pct / 100) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 475,
    "titulo": "Ajuste de Custo",
    "conceito_logica": "Aplicar redução percentual com valor * (1 - pct / 100) em função",
    "boas_vindas_aria": "Fase 475: aplicar_desconto() calcula o custo final após abatimento percentual.",
    "missoes": [
        {
            "titulo": "Criar aplicar_desconto(valor, pct) e calcular custo final",
            "objetivo": "Defina aplicar_desconto(valor, pct) retornando valor * (1 - pct / 100), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar por (1 - pct / 100) aplica o desconto diretamente sobre o valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o valor final de custo = 200 com desc_pct = 15."]},
                {"titulo": "Exemplo neutro", "exemplo": "def desc(v, p):\n    return v * (1 - p / 100)\n\nprint(desc(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina aplicar_desconto(valor, pct), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desconto aplicado! Energia atual: {energia}.",
            "dicas": ["Retorne valor * (1 - pct / 100) e chame print(aplicar_desconto(custo, desc_pct))."],
        },
        {
            "titulo": "Exibir o valor abatido com custo * (desc_pct / 100)",
            "objetivo": "Use print(custo * (desc_pct / 100)) para exibir o abatimento.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Isolar o abatimento ajuda a conferência contábil do lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quanto foi abatido de custo = 200."]},
                {"titulo": "Exemplo neutro", "exemplo": "v, p = 100, 10\nprint(v * (p / 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba custo * (desc_pct / 100) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Abatimento exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(custo * (desc_pct / 100))."],
        },
    ],
}
