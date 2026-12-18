# -*- coding: utf-8 -*-
"""Fase 496 — Combinar all() e any() na auditoria de prontidão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "modulos_ok": [True, True, True, True]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba all(modulos_ok) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "alertas": [False, False, True]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba any(alertas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 496,
    "titulo": "Dupla Auditoria",
    "conceito_logica": "Distinguir prontidão total com all() e sinalização ativa com any()",
    "boas_vindas_aria": "Fase 496: all() confirma os módulos; any() sinaliza o pulso final de encerramento.",
    "missoes": [
        {
            "titulo": "Confirmar prontidão de todos os módulos com all()",
            "objetivo": "Use print(all(modulos_ok)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["all() exige que cada módulo esteja aprovado sem exceção."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se modulos_ok está 100% verdadeiro."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [True, True]\nprint(all(xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(modulos_ok) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Prontidão total confirmada! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(modulos_ok))."],
        },
        {
            "titulo": "Detectar sinalização ativa em alertas com any()",
            "objetivo": "Use print(any(alertas)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["any() confirma a presença de ao menos um sinal ativo na lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se existe algum sinal ativo em alertas."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [False, True]\nprint(any(xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(alertas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pulso final detectado! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(alertas))."],
        },
    ],
}
