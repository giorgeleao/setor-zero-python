# -*- coding: utf-8 -*-
"""Fase 46 — Compor funções pequenas que chamam umas às outras."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie duas funções onde uma chama a outra e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "watts": 2500}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que converta watts para kW (watts / 1000) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 46,
    "titulo": "Engrenagens Modulares",
    "conceito_logica": "Dividir problemas em funções pequenas que cooperam",
    "boas_vindas_aria": "Fase 46: funções podem chamar outras funções para manter cada tarefa simples.",
    "missoes": [
        {
            "titulo": "Encadear duas funções",
            "objetivo": "Defina duas funções (uma usando o retorno da outra) e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função pode chamar outra função dentro de si, formando blocos limpos e fáceis de manter."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule um valor base em uma função e aplique um bônus em outra."]},
                {"titulo": "Exemplo neutro", "exemplo": "def base(x):\n    return x + 5\n\ndef total(x):\n    return base(x) * 2\n\nprint(total(10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie duas funções encadeadas e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Composição de funções executada! Energia atual: {energia}.",
            "dicas": ["Defina ambas as funções com def antes de chamar a principal no print()."],
        },
        {
            "titulo": "Converter watts para quilowatts em função",
            "objetivo": "Crie uma função para_kw(w) que retorne w / 1000, chame com watts e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Funções de conversão isolam fórmulas matemáticas e deixam o restante do código legível."]},
                {"titulo": "História e contexto", "paragrafos": ["A leitura está em watts = 2500. Converta para kW dividindo por 1000."]},
                {"titulo": "Exemplo neutro", "exemplo": "def para_metros(cm):\n    return cm / 100\n\nprint(para_metros(350))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função de conversão, passe watts e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Conversão modular concluída! Energia atual: {energia}.",
            "dicas": ["Use return w / 1000 dentro da função e print(para_kw(watts))."],
        },
    ],
}