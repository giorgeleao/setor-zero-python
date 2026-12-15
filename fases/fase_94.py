# -*- coding: utf-8 -*-
"""Fase 94 — Estruturar blocos try / except / else para fluxo claro."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor_str": "120"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use try / except / else ao converter valor_str com int(valor_str) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor_str": "erro"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use try / except com valor_str = 'erro' e exiba o tratamento com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 94,
    "titulo": "Fluxo Resiliente",
    "conceito_logica": "Usar try / except / else para separar sucesso de tratamento de erro",
    "boas_vindas_aria": "Fase 94: o bloco else no try/except roda apenas quando não ocorre nenhuma exceção.",
    "missoes": [
        {
            "titulo": "Executar bloco else quando conversão dá certo",
            "objetivo": "Use try, except ValueError e else para exibir o número convertido de valor_str com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em try / except / else, o código dentro de else só executa se o try terminar sem levantar erro."]},
                {"titulo": "História e contexto", "paragrafos": ["Recebemos valor_str = \"120\". Converta para inteiro com segurança."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "42"\ntry:\n    num = int(txt)\nexcept ValueError:\n    print("Falha")\nelse:\n    print(num * 2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use try / except / else com int(valor_str) e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Caminho de sucesso validado com else! Energia atual: {energia}.",
            "dicas": ["Coloque else: após o bloco except e imprima o valor convertido."],
        },
        {
            "titulo": "Capturar erro quando valor_str é inválido",
            "objetivo": "Com valor_str = \"erro\", use try / except ValueError: para exibir uma mensagem com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando int() recebe um texto não numérico, ele dispara ValueError e desvia direto para o except."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora valor_str vale \"erro\". Garanta uma mensagem amigável sem travar."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "abc"\ntry:\n    num = int(txt)\n    print(num)\nexcept ValueError:\n    print("Entrada invalida")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Proteja int(valor_str) com try / except ValueError: e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Exceção capturada com limpeza! Energia atual: {energia}.",
            "dicas": ["Use except ValueError: e imprima um aviso com print()."],
        },
    ],
}