# -*- coding: utf-8 -*-
"""Fase 44 — Proteger operações contra falhas com try e except."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "entrada": "abc"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use try / except ao converter entrada com int(entrada) e exiba uma mensagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "total": 100, "divisor": 0}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use try / except para tratar total / divisor e exiba um aviso com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 44,
    "titulo": "Escudo contra Falhas",
    "conceito_logica": "Capturar exceções com blocos try e except",
    "boas_vindas_aria": "Fase 44: com try e except, seu programa não trava quando recebe um dado inválido.",
    "missoes": [
        {
            "titulo": "Tratar conversão inválida com try/except",
            "objetivo": "Tente int(entrada) dentro de try: e capture a falha no except: exibindo com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O bloco try executa um código arriscado; se ocorrer erro, o Python salta para o except sem quebrar o programa."]},
                {"titulo": "História e contexto", "paragrafos": ["O campo entrada chegou com \"abc\" em vez de número."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "xyz"\ntry:\n    print(int(txt))\nexcept ValueError:\n    print("Numero invalido")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use try e except para tentar converter entrada em int e exibir uma mensagem com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Conversão protegida contra falhas! Energia atual: {energia}.",
            "dicas": ["Use except ValueError: ou except Exception: com print() indentado."],
        },
        {
            "titulo": "Proteger divisão por zero com try/except",
            "objetivo": "Tente total / divisor dentro de try: e trate ZeroDivisionError no except: com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir por zero gera ZeroDivisionError, que pode ser capturado e tratado com segurança."]},
                {"titulo": "História e contexto", "paragrafos": ["O medidor informou total = 100 e divisor = 0."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a, b = 10, 0\ntry:\n    print(a / b)\nexcept ZeroDivisionError:\n    print("Divisao por zero")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Proteja total / divisor com try/except e mostre um aviso com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Divisão protegida! Energia atual: {energia}.",
            "dicas": ["Use except ZeroDivisionError: (ou except Exception:) e imprima a mensagem."],
        },
    ],
}