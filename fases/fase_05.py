# -*- coding: utf-8 -*-
"""Fase 5: Decisões com if e else — Capítulo 5 da reconstrução."""
import ast


def _tem_if_com_else(arvore):
    return any(
        isinstance(no, ast.If) and bool(no.orelse)
        for no in ast.walk(arvore)
    )


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if "temperatura" not in env or not _eh_numero(env["temperatura"]):
        return "Defina a variável numérica 'temperatura' antes da condição."
    if not _tem_if_com_else(arvore):
        return "Use uma estrutura condicional completa com if e else."
    if env["temperatura"] <= 35:
        return "Para testar o alarme de calor (> 35), defina 'temperatura' maior que 35 (ex.: 42)."
    if not saida.strip():
        return "Exiba sua mensagem de alerta dentro do bloco if."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "carga" not in env or not _eh_numero(env["carga"]):
        return "Defina a variável numérica 'carga' antes da condição."
    if not _tem_if_com_else(arvore):
        return "Use uma estrutura condicional completa com if e else."
    if env["carga"] >= 50:
        return "Para testar o modo de economia (< 50), defina 'carga' menor que 50 (ex.: 25)."
    if not saida.strip():
        return "Exiba sua mensagem no bloco else quando a carga estiver baixa."
    return None


FASE = {
    "numero": 5,
    "titulo": "Decisões com if e else",
    "boas_vindas_aria": (
        "Capítulo 5 — Autonomia da Cidade: Você não pode ficar vigiando cada sensor "
        "o dia inteiro. Vamos ensinar o sistema a tomar decisões sozinho usando if e else!"
    ),
    "regras_ast": [
        ["if e else", "Obrigatório ter bloco if acompanhado de else."],
        ["Indentação", "Use recuo (4 espaços) dentro do if e do else."],
        ["Mensagens livres", "Escreva os avisos da sua central do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Alerta de Temperatura",
            "objetivo": "Crie temperatura (> 35) e use if/else para exibir suas mensagens de alerta e normalidade.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 35,
            "sucesso": (
                "Os aspersores e estufas do Parque Botânico entraram em modo automático! "
                "Nenhuma planta corre risco de superaquecer. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina temperatura = 42 e escreva if temperatura > 35:.",
                "Indente um print(...) no if e outro no else: com os avisos que você quiser.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Onda de Calor no Parque Botânico",
                    "paragrafos": [
                        "As estufas do Parque Botânico começaram a esquentar rápido sob o sol da tarde. Se passar de 35 graus, as mudas raras podem secar.",
                        "ARIA abre o módulo de automação: 'Programe um teste com if e else para disparar o alerta sempre que temperatura > 35.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'calor = 40\nif calor > 35:\n    print("Resfriamento ligado")\nelse:\n    print("Clima estável")',
                },
            ],
        },
        {
            "titulo": "Reserva de Emergência",
            "objetivo": "Crie carga (< 50) e use if carga >= 50: com else: para exibir suas mensagens.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 40,
            "sucesso": (
                "A Estação de Dados ativou o escudo de economia e protegeu todos os "
                "arquivos históricos do Setor Zero! Energia atual: {energia}."
            ),
            "dicas": [
                "Defina carga = 25 e teste if carga >= 50:.",
                "No ramo else:, exiba sua mensagem de ativação do modo econômico.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Protegendo a Estação de Dados",
                    "paragrafos": [
                        "À noite, sem sol nos painéis, a carga da Estação de Dados caiu para 25%. Se não entrarmos em modo econômico abaixo de 50%, perderemos os registros salvos.",
                        "ARIA confia o comando a você: 'Use if carga >= 50: para operação normal e else: para ativar a reserva.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'bateria = 30\nif bateria >= 50:\n    print("Potência total")\nelse:\n    print("Modo econômico ativado")',
                },
            ],
        },
    ],
}