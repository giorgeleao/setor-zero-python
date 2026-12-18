# -*- coding: utf-8 -*-
"""Fase 233 — Calcular diferença absoluta com abs()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leitura": 65, "alvo": 80}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule abs(leitura - alvo) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leitura": 65, "alvo": 80, "tolerancia": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se abs(leitura - alvo) <= tolerancia e exiba True ou False com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 233,
    "titulo": "Margem Absoluta",
    "conceito_logica": "Medir distância numérica sem sinal com abs() e comparar com tolerância",
    "boas_vindas_aria": "Fase 233: abs(a - b) mede a distância entre dois números sempre como valor não negativo.",
    "missoes": [
        {
            "titulo": "Calcular distância abs(leitura - alvo) entre leitura (65) e alvo (80)",
            "objetivo": "Use print(abs(leitura - alvo)) para exibir a diferença absoluta.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função abs() retorna o valor absoluto de uma diferença, evitando números negativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a distância absoluta entre leitura = 65 e alvo = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = 12\nb = 30\nprint(abs(a - b))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba abs(leitura - alvo) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Diferença absoluta calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(abs(leitura - alvo))."],
        },
        {
            "titulo": "Verificar se abs(leitura - alvo) <= tolerancia (20)",
            "objetivo": "Use print(abs(leitura - alvo) <= tolerancia) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar abs(leitura - alvo) <= tolerancia verifica se a leitura está dentro da faixa aceitável."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se a distância até alvo = 80 está dentro de tolerancia = 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "a = 12\nb = 30\nprint(abs(a - b) <= 25)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba abs(leitura - alvo) <= tolerancia usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Faixa de tolerância verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(abs(leitura - alvo) <= tolerancia)."],
        },
    ],
}
