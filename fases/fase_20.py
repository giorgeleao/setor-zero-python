# -*- coding: utf-8 -*-
"""Fase 20 - Funções de Rede (def e return)."""
import ast


def _tem_def(arvore, nome):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef) and no.name == nome:
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_def(arvore, "calcular_reserva"):
        return "Cria a função def calcular_reserva():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro da função para devolver o valor da reserva."
    if env.get("resultado") != 80 or saida.strip() != "80":
        return "Com base = 50 e extra = 30, devolve base + extra, chama calcular_reserva() e exibe resultado."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_def(arvore, "status_rede"):
        return "Cria a função def status_rede():"
    if not any(isinstance(no, ast.Return) for no in ast.walk(arvore)):
        return "Usa return dentro da função para devolver 'ESTAVEL'."
    if env.get("resultado") != "ESTAVEL" or saida.strip() != "ESTAVEL":
        return 'Retorna "ESTAVEL" dentro de status_rede(), chama status_rede() e exibe resultado.'
    return None


FASE = {
    "numero": 20,
    "titulo": "Funções da Metrópole",
    "boas_vindas_aria": "Fechando o segundo bloco de 10 fases! Vamos criar funções que calculam e retornam respostas.",
    "missoes": [
        {
            "titulo": "Reserva com Return",
            "objetivo": "Com base = 50 e extra = 30, cria def calcular_reserva(): que faz return base + extra, chama calcular_reserva() e exibe resultado.",
            "secoes": [
                {
                    "titulo": "Funções que devolvem valores",
                    "paragrafos": [
                        "Quando uma função usa return, ela entrega um valor de volta para quem a chamou.",
                        "Aqui, o valor retornado fica salvo em resultado após chamar a função.",
                    ],
                    "exemplo": "a = 10\nb = 20\ndef somar():\n    return a + b\n\nsomar()\nprint(resultado)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "base": 50, "extra": 30},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Reserva calculada pela função! Energia atual: {energia}.",
            "dicas": [
                "Escreve def calcular_reserva(): e, com 4 espaços, return base + extra.",
                "Fora da função, chama calcular_reserva().",
                "Depois exibe print(resultado).",
            ],
        },
        {
            "titulo": "Diagnóstico da Rede",
            "objetivo": 'Cria def status_rede(): que faz return "ESTAVEL", chama status_rede() e exibe resultado.',
            "secoes": [
                {
                    "titulo": "Retornando textos",
                    "paragrafos": [
                        "Uma função também pode retornar textos entre aspas.",
                    ],
                    "exemplo": 'def modo():\n    return "ATIVO"\n\nmodo()\nprint(resultado)',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 60,
            "sucesso": "Segundo lote de 10 fases concluído! A cidade segue crescendo rumo à metrópole. Energia atual: {energia}.",
            "dicas": [
                'Dentro de def status_rede(): escreve return "ESTAVEL".',
                "Chama status_rede() na linha seguinte fora da função.",
                "Mostra o retorno com print(resultado).",
            ],
        },
    ],
}