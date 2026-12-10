# -*- coding: utf-8 -*-
"""Fase 02 - Memória do Setor (variáveis e atribuição)."""
import ast


def _tem_atribuicao(arvore, nome):
    for no in ast.walk(arvore):
        if isinstance(no, ast.Assign):
            for alvo in no.targets:
                if isinstance(alvo, ast.Name) and alvo.id == nome:
                    return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_atribuicao(arvore, "energia"):
        return "Cria a variável energia usando o sinal de atribuição =."
    if env.get("energia") != 50:
        return "Guarda exatamente o número 50 na variável energia."
    if saida.strip() != "50":
        return "Exibe o valor da variável energia usando print(energia)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_atribuicao(arvore, "setor") or not _tem_atribuicao(arvore, "nivel"):
        return "Cria as variáveis setor e nivel."
    if env.get("setor") != "Norte" or env.get("nivel") != 2:
        return 'Define setor = "Norte" e nivel = 2.'
    if saida.strip() != "Norte 2":
        return "Exibe setor e nivel juntos no print: print(setor, nivel)."
    return None


FASE = {
    "numero": 2,
    "titulo": "Memória do Setor",
    "boas_vindas_aria": "Agora que a energia circula, vamos ensinar o sistema a guardar valores usando variáveis.",
    "missoes": [
        {
            "titulo": "Reservatório de Carga",
            "objetivo": "Cria a variável energia com valor 50 e exibe seu valor na tela.",
            "secoes": [
                {
                    "titulo": "Variáveis",
                    "paragrafos": [
                        "Uma variável é uma caixa com nome na memória do computador para guardar um dado.",
                        "O sinal = significa guardar (atribuir) o valor da direita dentro do nome da esquerda.",
                    ],
                    "exemplo": "carga = 30\nprint(carga)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Memória calibrada! A Torre de Dados foi ativada. Energia atual: {energia}.",
            "dicas": [
                "Escreve energia = 50 na primeira linha (números não levam aspas).",
                "Na segunda linha, usa print(energia) sem aspas ao redor de energia.",
                "Se colocares aspas em print(\"energia\"), ele mostra a palavra e não o número 50.",
            ],
        },
        {
            "titulo": "Identificação de Zona",
            "objetivo": 'Cria setor = "Norte" e nivel = 2, e exibe ambos com print(setor, nivel).',
            "secoes": [
                {
                    "titulo": "Textos e números juntos",
                    "paragrafos": [
                        "Podes passar mais de um valor para print() separando por vírgula.",
                        "O Python coloca um espaço automático entre os valores exibidos.",
                    ],
                    "exemplo": 'zona = "Sul"\ncodigo = 1\nprint(zona, codigo)',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Zona registrada! O Relé de Transmissão entrou na rede. Energia atual: {energia}.",
            "dicas": [
                'Lembra que "Norte" é texto (precisa de aspas) e 2 é número (sem aspas).',
                "Usa vírgula dentro do print: print(setor, nivel).",
                "Confere a letra maiúscula em Norte.",
            ],
        },
    ],
}