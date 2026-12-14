# -*- coding: utf-8 -*-
"""Fase 13 — Combinar condições com and e or."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "chave_ativa": True, "energia_ok": True}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma condição com and dentro de if e exiba uma mensagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "alarme_manual": False, "sensor_fogo": True}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma condição com or dentro de if e exiba uma mensagem com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 13,
    "titulo": "Portão de Dupla Trava",
    "conceito_logica": "Combinar regras booleanas com and e or",
    "boas_vindas_aria": "Fase 13: vamos exigir duas condições juntas com and ou apenas uma com or.",
    "missoes": [
        {
            "titulo": "Exigir duas condições com and",
            "objetivo": "Use if chave_ativa and energia_ok: e exiba uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Com o operador and, a condição só é verdadeira quando AMBAS as partes forem verdadeiras.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A comporta principal exige chave_ativa e energia_ok para liberar a passagem.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'tem_cracha = True\nporta_aberta = True\nif tem_cracha and porta_aberta:\n    print("Acesso permitido")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if chave_ativa and energia_ok: com print(...) indentado.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Trava dupla verificada! Energia atual: {energia}.",
            "dicas": [
                "Use a palavra and entre as duas variáveis.",
                "Não esqueça os dois-pontos (:) e a indentação do print().",
            ],
        },
        {
            "titulo": "Disparar alerta com or",
            "objetivo": "Use if alarme_manual or sensor_fogo: e exiba um aviso com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Com o operador or, a condição é verdadeira se PELO MENOS UMA das partes for verdadeira.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O sistema de emergência dispara se alarme_manual estiver ativo OU sensor_fogo detectar calor.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'chuva = False\nrega = True\nif chuva or rega:\n    print("Solo umido")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if alarme_manual or sensor_fogo: e mostre uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Alerta monitorado com or! Energia atual: {energia}.",
            "dicas": [
                "Use or entre alarme_manual e sensor_fogo.",
                "Indente o print() dentro do bloco if.",
            ],
        },
    ],
}