# -*- coding: utf-8 -*-
"""Fase 04 — Atualizar variáveis com operadores compostos (+= e -=)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bateria": 40}


def _ver_m1(arvore, saida, env, ini):
    if env.get("bateria") == ini.get("bateria"):
        return "Altere bateria usando += (por exemplo: bateria += 25) e exiba com print(bateria)."
    if not saida.strip():
        return "Exiba o novo valor de bateria com print(bateria)."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "reserva": 90}


def _ver_m2(arvore, saida, env, ini):
    if env.get("reserva") == ini.get("reserva"):
        return "Atualize reserva usando -= (por exemplo: reserva -= 20) e exiba com print(reserva)."
    if not saida.strip():
        return "Exiba o valor atualizado de reserva com print(reserva)."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 4,
    "titulo": "Recarga e Consumo",
    "conceito_logica": "Atualizar o valor de uma variável com += e -=",
    "boas_vindas_aria": "Fase 4: vamos somar e subtrair direto sobre variáveis existentes.",
    "missoes": [
        {
            "titulo": "Aumentar bateria com +=",
            "objetivo": "Use += na variável bateria e exiba o valor com print(bateria).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende como somar um valor direto ao que já está guardado em uma variável usando +=.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável bateria começa em 40. Vamos adicionar carga com +=.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "pontos = 15\npontos += 10\nprint(pontos)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva bateria += ... e exiba o resultado com print(bateria).",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Bateria recarregada! Energia atual: {energia}.",
            "dicas": [
                "A variável bateria já existe com valor 40.",
                "Use bateria += 25 (ou outro número) e depois print(bateria).",
            ],
        },
        {
            "titulo": "Reduzir reserva com -=",
            "objetivo": "Use -= na variável reserva e exiba o valor com print(reserva).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Assim como += soma ao valor atual, -= subtrai um valor direto do conteúdo da variável.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável reserva começa em 90 e abasteceu um painel local. Registre essa redução.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "saldo = 50\nsaldo -= 12\nprint(saldo)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva reserva -= ... e exiba o resultado com print(reserva).",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Reserva ajustada! Energia atual: {energia}.",
            "dicas": [
                "A variável reserva começa valendo 90.",
                "Use reserva -= 20 (ou outro número) e depois print(reserva).",
            ],
        },
    ],
}