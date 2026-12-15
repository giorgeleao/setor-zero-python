# -*- coding: utf-8 -*-
"""Fase 89 — Validar campos obrigatórios e faixas de valores em registros."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "registro": {"id": "S1", "carga": 85}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se 'carga' está em registro (ou se 0 <= registro['carga'] <= 100) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "registro": {"id": "S1", "carga": 85}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função validar_carga(c) que retorne True/False ou mensagem e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 89,
    "titulo": "Validador de Registros",
    "conceito_logica": "Verificar presença de chaves e faixas numéricas em registros",
    "boas_vindas_aria": "Fase 89: validar campos e faixas evita que dados fora do padrão entrem no sistema.",
    "missoes": [
        {
            "titulo": "Checar faixa de carga (0 a 100) em registro",
            "objetivo": "Use if \"carga\" in registro and 0 <= registro[\"carga\"] <= 100: e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear comparações como 0 <= x <= 100 em Python testa se um número está dentro de um intervalo fechado."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário registro tem {\"id\": \"S1\", \"carga\": 85}. Confira se a carga está entre 0 e 100."]},
                {"titulo": "Exemplo neutro", "exemplo": 'item = {"pct": 50}\nif "pct" in item and 0 <= item["pct"] <= 100:\n    print("Valido")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Valide a presença de \"carga\" e a faixa 0 <= carga <= 100 e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa de carga validada! Energia atual: {energia}.",
            "dicas": ["Use and para juntar a checagem da chave com o intervalo 0 <= ... <= 100."],
        },
        {
            "titulo": "Encapsular validação em função",
            "objetivo": "Defina uma função que receba a carga, valide se está entre 0 e 100, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar regras de validação dentro de funções permite reutilizá-las em vários pontos do código."]},
                {"titulo": "História e contexto", "paragrafos": ["Passe registro[\"carga\"] para sua função de validação e mostre a resposta."]},
                {"titulo": "Exemplo neutro", "exemplo": "def faixa_ok(v):\n    return 0 <= v <= 100\n\nprint(faixa_ok(75))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a função de validação, chame com registro[\"carga\"] e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Função de validação testada! Energia atual: {energia}.",
            "dicas": ["Retorne 0 <= v <= 100 ou uma mensagem usando if/else dentro da função."],
        },
    ],
}