# -*- coding: utf-8 -*-
"""Fase 07 - Múltiplas Condições (elif, and, or, not)."""
import ast


def _verificar_m1(arvore, saida, env, ini):
    tem_elif = any(isinstance(no, ast.If) and any(isinstance(x, ast.If) for x in no.orelse) for no in ast.walk(arvore))
    if not tem_elif:
        return "Usa if, elif e else para classificar os três níveis de tensão."
    if saida.strip() != "ESTAVEL":
        return "Para tensao = 220, a saída deve ser ESTAVEL."
    return None


def _verificar_m2(arvore, saida, env, ini):
    tem_bool = any(isinstance(no, ast.BoolOp) for no in ast.walk(arvore))
    if not tem_bool:
        return "Combina as condições usando and (e) ou or (ou)."
    if saida.strip() != "PORTAL ABERTO":
        return "Como chave == 1 and energia >= 100 são verdadeiros, exibe PORTAL ABERTO."
    return None


FASE = {
    "numero": 7,
    "titulo": "Malha Lógica",
    "boas_vindas_aria": "Com elif, and e or, o núcleo da metrópole consegue avaliar regras combinadas.",
    "missoes": [
        {
            "titulo": "Regulador de Tensão",
            "objetivo": 'Com tensao = 220: se tensao < 180 exibe "BAIXA", elif tensao <= 240 exibe "ESTAVEL", else exibe "ALTA".',
            "secoes": [
                {
                    "titulo": "elif (senão se)",
                    "paragrafos": [
                        "elif é a junção de else + if ('senão se'). Serve para testar várias faixas em sequência.",
                    ],
                    "exemplo": 'nota = 7\nif nota < 5:\n    print("BAIXA")\nelif nota <= 8:\n    print("MEDIA")\nelse:\n    print("ALTA")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "tensao": 220},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Tensão regulada com precisão! Energia atual: {energia}.",
            "dicas": [
                "Primeira condição: if tensao < 180:",
                "Segunda condição: elif tensao <= 240:",
                "Último caso: else: (sem condição, apenas dois-pontos).",
            ],
        },
        {
            "titulo": "Protocolo de Segurança",
            "objetivo": 'Com chave = 1 e energia = 150, usa if chave == 1 and energia >= 100: para exibir "PORTAL ABERTO".',
            "secoes": [
                {
                    "titulo": "Conectivos and, or e not",
                    "paragrafos": [
                        "and (e): exige que as duas condições sejam verdadeiras.",
                        "or (ou): basta uma das condições ser verdadeira.",
                        "not (não): inverte verdadeiro para falso e vice-versa.",
                    ],
                    "exemplo": 'ativo = 1\ncarga = 90\nif ativo == 1 and carga >= 80:\n    print("LIBERADO")',
                }
            ],
            "inicial": lambda ctx: {"energia": 150, "chave": 1},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Portal de acesso destravado! Energia atual: {energia}.",
            "dicas": [
                "Escreve as duas comparações ligadas por and: if chave == 1 and energia >= 100:",
                'Dentro do bloco recuado, coloca print("PORTAL ABERTO").',
                "Confere se usaste == na comparação da chave.",
            ],
        },
    ],
}