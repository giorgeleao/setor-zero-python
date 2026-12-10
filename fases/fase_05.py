# -*- coding: utf-8 -*-
"""Fase 05 - Sensores e Comparações (==, !=, >, <, >=, <=)."""
import ast


def _tem_compare(arvore):
    return any(isinstance(no, ast.Compare) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_compare(arvore):
        return "Usa um operador de comparação (como > ou >=) para testar a temperatura."
    if env.get("alerta") is not True:
        return "Guarda em alerta a comparação temperatura > limite."
    if saida.strip() != "True":
        return "Exibe o valor de alerta com print(alerta)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_compare(arvore):
        return "Usa comparações (== e >=) para verificar os sensores."
    if env.get("codigo_ok") is not True or env.get("carga_ok") is not False:
        return "Define codigo_ok = (codigo == 404) e carga_ok = (carga >= 80)."
    if saida.strip() != "True False":
        return "Exibe codigo_ok e carga_ok com print(codigo_ok, carga_ok)."
    return None


FASE = {
    "numero": 5,
    "titulo": "Sensores Lógicos",
    "boas_vindas_aria": "Agora a cidade precisa avaliar sensores e responder Verdadeiro (True) ou Falso (False).",
    "missoes": [
        {
            "titulo": "Monitor Térmico",
            "objetivo": "Com temperatura = 82 e limite = 75, cria alerta = temperatura > limite e exibe alerta.",
            "secoes": [
                {
                    "titulo": "Comparações em Python",
                    "paragrafos": [
                        "Comparações devolvem True (verdadeiro) ou False (falso).",
                        "Principais sinais: > (maior), < (menor), >= (maior ou igual), <= (menor ou igual), == (igual) e != (diferente).",
                    ],
                    "exemplo": "nivel = 90\ncheio = nivel >= 80\nprint(cheio)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "temperatura": 82, "limite": 75},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Sensor calibrado! A Via Expressa Neon ganhou sinalização. Energia atual: {energia}.",
            "dicas": [
                "Escreve alerta = temperatura > limite.",
                "Como 82 é maior que 75, alerta vai guardar True.",
                "Usa print(alerta) para exibir o resultado.",
            ],
        },
        {
            "titulo": "Verificação Dupla",
            "objetivo": "Com codigo = 404 e carga = 65, define codigo_ok = codigo == 404 e carga_ok = carga >= 80, e exibe ambos.",
            "secoes": [
                {
                    "titulo": "Diferença entre = e ==",
                    "paragrafos": [
                        "Um sinal (=) guarda um valor na variável.",
                        "Dois sinais (==) perguntam se dois valores são iguais.",
                    ],
                    "exemplo": "senha = 123\nvalida = senha == 123\nprint(valida)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "codigo": 404, "carga": 65},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Sensores sincronizados! O Núcleo Metropolitano está ativo. Energia atual: {energia}.",
            "dicas": [
                "Para igualdade usa dois sinais: codigo_ok = codigo == 404.",
                "Para carga mínima usa >=: carga_ok = carga >= 80.",
                "Mostra ambos na tela: print(codigo_ok, carga_ok).",
            ],
        },
    ],
}