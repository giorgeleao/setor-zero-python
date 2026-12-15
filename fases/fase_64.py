# -*- coding: utf-8 -*-
"""Fase 64 — Formatar casas decimais e porcentagens com f-strings."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "eficiencia": 0.875}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Formate eficiencia usando f-string (ex.: :.1% ou :.2f) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tensao": 220.456}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Formate tensao com duas casas decimais (:.2f) em f-string e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 64,
    "titulo": "Visor de Precisão",
    "conceito_logica": "Formatar decimais (:.2f) e percentuais (:.1%) com f-strings",
    "boas_vindas_aria": "Fase 64: f-strings controlam quantas casas decimais ou porcentagens aparecem na tela.",
    "missoes": [
        {
            "titulo": "Exibir eficiência em percentual com f-string",
            "objetivo": "Use f\"{eficiencia:.1%}\" (ou similar) dentro de print() para mostrar o percentual.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dentro de uma f-string, :.1% multiplica por 100 e exibe com 1 casa decimal seguida de %."]},
                {"titulo": "História e contexto", "paragrafos": ["A turbina registrou eficiencia = 0.875. Exiba de forma legível."]},
                {"titulo": "Exemplo neutro", "exemplo": 'taxa = 0.25\nprint(f"Carga: {taxa:.0%}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Formate eficiencia como percentual em uma f-string e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Percentual exibido com precisão! Energia atual: {energia}.",
            "dicas": ["Use :.1% dentro das chaves da f-string."],
        },
        {
            "titulo": "Limitar tensão a duas casas decimais (:.2f)",
            "objetivo": "Use f\"{tensao:.2f}\" dentro de print() para exibir tensao com 2 casas decimais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O especificador :.2f formata um número decimal com exatamente duas casas após o ponto."]},
                {"titulo": "História e contexto", "paragrafos": ["O voltímetro marcou tensao = 220.456. Ajuste para duas casas decimais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'medida = 12.3456\nprint(f"{medida:.2f}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Formate tensao com :.2f em f-string e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tensão formatada em duas casas! Energia atual: {energia}.",
            "dicas": ["Escreva print(f\"{tensao:.2f}\")."],
        },
    ],
}