# -*- coding: utf-8 -*-
"""Fase 143 — Medir distância numérica com abs() e checar tolerância."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "medido": 92, "esperado": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a diferença absoluta com abs(medido - esperado) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "medido": 92, "esperado": 100, "tolerancia": 10}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se abs(medido - esperado) <= tolerancia e exiba o booleano com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 143,
    "titulo": "Margem de Erro",
    "conceito_logica": "Usar abs(a - b) para medir distância e validar tolerância",
    "boas_vindas_aria": "Fase 143: abs(a - b) mede a distância entre dois valores sem depender de qual é maior.",
    "missoes": [
        {
            "titulo": "Calcular desvio absoluto entre medido e esperado",
            "objetivo": "Use print(abs(medido - esperado)) para exibir a diferença absoluta.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função abs() retorna o valor absoluto (sem sinal negativo) de uma diferença."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare medido = 92 com esperado = 100 usando valor absoluto."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = 18\nb = 25\nprint(abs(a - b))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba abs(medido - esperado) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desvio absoluto calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(abs(medido - esperado))."],
        },
        {
            "titulo": "Testar se o desvio está dentro da tolerância",
            "objetivo": "Use print(abs(medido - esperado) <= tolerancia) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar abs(medido - esperado) <= tolerancia verifica se o erro está na faixa aceitável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com tolerancia = 10, verifique se a diferença está dentro do limite."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = 18\nb = 25\ntol = 8\nprint(abs(a - b) <= tol)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba abs(medido - esperado) <= tolerancia com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tolerância verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(abs(medido - esperado) <= tolerancia)."],
        },
    ],
}