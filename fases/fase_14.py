# -*- coding: utf-8 -*-
"""Fase 14: Mensagens da Central — manipulação de textos (strings)."""
import ast


def _ini_14_1(ctx):
    return {"energia_base": ctx["energia"], "prefixo": "SETOR-ZERO", "codigo_canal": "alfa-07"}


def _ver_14_1(arvore, saida, env, ini):
    tem_binop_add = any(
        isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add)
        for no in ast.walk(arvore)
    )
    if not tem_binop_add:
        return "Junte textos usando o sinal + para montar a mensagem."
    if not saida.strip():
        return "Exiba o texto montado com print()."
    return None


def _eng_14_1(env, ini, saida):
    return ini["energia_base"] + 30


def _ini_14_2(ctx):
    return {"energia_base": ctx["energia"], "alerta": "sinal instavel na torre"}


def _ver_14_2(arvore, saida, env, ini):
    tem_metodo_texto = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Attribute)
        and no.func.attr in ("upper", "lower", "strip", "replace")
        for no in ast.walk(arvore)
    )
    if not tem_metodo_texto:
        return "Use um método de texto como .upper() ou .replace(...) em alerta."
    if not saida.strip():
        return "Exiba o texto transformado com print()."
    return None


def _eng_14_2(env, ini, saida):
    return ini["energia_base"] + 35


FASE = {
    "numero": 14,
    "titulo": "Mensagens da Central",
    "boas_vindas_aria": "Os comunicados do Setor Zero precisam de formatação clara. Vamos trabalhar com textos em Python.",
    "missoes": [
        {
            "titulo": "Juntar Textos com +",
            "objetivo": "Junte prefixo e codigo_canal usando + e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O rádio recebeu prefixo = 'SETOR-ZERO' e codigo_canal = 'alfa-07'. Precisamos montar uma identificação única.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Textos entre aspas são chamados de strings ('cadeias de caracteres').",
                        "Usar + entre textos junta (concatena) uma parte na outra.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Juntando primeiro nome e sobrenome com um espaço no meio:",
                    ],
                    "exemplo": 'nome = "Lucas"\nsobrenome = "Silva"\ncompleto = nome + " " + sobrenome\nprint(completo)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Combine prefixo e codigo_canal com + e mostre o texto final com print().",
                    ],
                },
            ],
            "inicial": _ini_14_1,
            "verificar": _ver_14_1,
            "energia_final": _eng_14_1,
            "sucesso": "Identificação do canal montada! Energia: {energia}.",
            "dicas": [
                'Use + entre as variáveis e, se quiser, um separador como " - ".',
                "Chame print(...) para mostrar o resultado.",
                "Confira os nomes prefixo e codigo_canal.",
            ],
        },
        {
            "titulo": "Transformar Texto com Métodos",
            "objetivo": "Aplique .upper() (ou outro método de texto) em alerta e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A mensagem alerta = 'sinal instavel na torre' chegou toda em minúsculas e precisa ganhar destaque.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Textos têm funções próprias chamadas após um ponto, como .upper() (deixa tudo em maiúsculas) e .replace(antigo, novo) (troca trechos).",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Transformando um aviso de cozinha em letras maiúsculas:",
                    ],
                    "exemplo": 'aviso = "agua fervendo"\nprint(aviso.upper())',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use alerta.upper() (ou outro método de texto) e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_14_2,
            "verificar": _ver_14_2,
            "energia_final": _eng_14_2,
            "sucesso": "Comunicado formatado com clareza! Energia: {energia}.",
            "dicas": [
                "Escreva alerta.upper() dentro de print(...).",
                "Não esqueça dos parênteses após upper.",
                "A variável alerta já existe na missão.",
            ],
        },
    ],
}