# -*- coding: utf-8 -*-
"""Fase 54 — Testar ausência de itens ou trechos com not in."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bloqueados": ["ERRO", "FALHA", "CRITICO"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use 'not in' dentro de um if e exiba uma mensagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "texto": "Sinal estavel no canal 4"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique com 'not in' se uma palavra não está em texto e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 54,
    "titulo": "Lista de Bloqueio",
    "conceito_logica": "Verificar quando algo NÃO está presente usando not in",
    "boas_vindas_aria": "Fase 54: às vezes queremos saber se um item está ausente — para isso usamos not in.",
    "missoes": [
        {
            "titulo": "Confirmar que 'OK' não está em bloqueados",
            "objetivo": "Use if \"OK\" not in bloqueados: e exiba uma mensagem com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão x not in colecao é verdadeira quando x não faz parte da lista, conjunto ou texto."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista bloqueados contém [\"ERRO\", \"FALHA\", \"CRITICO\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'proibidos = ["ADMIN"]\nif "GUEST" not in proibidos:\n    print("Liberado")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use if \"OK\" not in bloqueados: e mostre uma mensagem com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ausência verificada com not in! Energia atual: {energia}.",
            "dicas": ["Escreva not in (duas palavras) e termine o if com :."],
        },
        {
            "titulo": "Checar palavra ausente em texto",
            "objetivo": "Teste se \"queda\" not in texto usando if e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Assim como em listas, not in também funciona para checar se um trecho não aparece em uma string."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável texto contém \"Sinal estavel no canal 4\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'aviso = "Tudo certo"\nif "erro" not in aviso:\n    print("Sem erros")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use if \"queda\" not in texto: e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mensagem inspecionada com not in! Energia atual: {energia}.",
            "dicas": ["Use if \"queda\" not in texto: e indente o print()."],
        },
    ],
}