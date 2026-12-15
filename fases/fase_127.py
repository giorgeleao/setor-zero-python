# -*- coding: utf-8 -*-
"""Fase 127 — Limitar valores a um intervalo mínimo e máximo (clamping)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "potencia": 135, "teto": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Limite potencia ao teto usando min(potencia, teto) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [-10, 40, 120, 75]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Aplique limite entre 0 e 100 em cada item de sinais (max(0, min(100, x))) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 127,
    "titulo": "Limitador de Faixa",
    "conceito_logica": "Restringir números a um intervalo [minimo, maximo] com min() e max()",
    "boas_vindas_aria": "Fase 127: min() corta excessos e max() segura quedas abaixo do piso.",
    "missoes": [
        {
            "titulo": "Cortar excesso de potencia no teto 100",
            "objetivo": "Use print(min(potencia, teto)) para limitar potencia a no máximo teto.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar min(valor, teto) impede que um número ultrapasse o limite superior."]},
                {"titulo": "História e contexto", "paragrafos": ["A leitura potencia vale 135, mas o teto da linha é 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "vel = 95\nlimite = 80\nprint(min(vel, limite))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(potencia, teto) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Excesso contido no teto! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(potencia, teto))."],
        },
        {
            "titulo": "Restringir toda a lista sinais ao intervalo 0..100",
            "objetivo": "Use [max(0, min(100, x)) for x in sinais] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar max(0, min(100, x)) mantém qualquer valor preso entre 0 e 100."]},
                {"titulo": "História e contexto", "paragrafos": ["Ajuste sinais = [-10, 40, 120, 75] para ficar dentro de 0 a 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [-5, 50, 150]\nprint([max(0, min(100, n)) for n in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Restrinja sinais a 0..100 com max(0, min(100, x)) e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sinais ajustados à faixa 0..100! Energia atual: {energia}.",
            "dicas": ["Use [max(0, min(100, x)) for x in sinais] dentro de print()."],
        },
    ],
}