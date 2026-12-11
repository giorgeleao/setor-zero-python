# -*- coding: utf-8 -*-
"""Fase 8: Controle Contínuo com while — Capítulo 8 da reconstrução."""
import ast


def _tem_while(arvore):
    return any(isinstance(no, ast.While) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Use um laço 'while' para repetir enquanto a condição for verdadeira."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba mensagens dentro do laço while para acompanhar cada rodada."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Use um laço 'while' para controlar o ciclo até atingir o limite desejado."
    if not saida.strip():
        return "Exiba o progresso ou a conclusão do ciclo usando print(...)."
    return None


FASE = {
    "numero": 8,
    "titulo": "Controle Contínuo com while",
    "boas_vindas_aria": (
        "Capítulo 8 — Bombas e Contadores: Nem sempre sabemos o número exato de "
        "passos antes de começar. Às vezes o sistema precisa rodar 'enquanto' uma "
        "condição for verdadeira — é aí que entra o while!"
    ),
    "regras_ast": [
        ["while <condicao>:", "Obrigatório usar laço while com condição que tenha fim."],
        ["Atualização da variável", "Altere a variável da condição dentro do while para evitar loop infinito."],
        ["Mensagens livres", "Escreva os registros do ciclo do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Contagem de Pressurização",
            "objetivo": "Crie um contador e use 'while' para exibir etapas até encerrar a contagem.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 50,
            "sucesso": (
                "Tubulações pressurizadas com estabilidade! O laço while parou no "
                "ponto exato sem travar a rede. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma variável como etapa = 1 e use while etapa <= 3:.",
                "Dentro do while, exiba uma mensagem e faça etapa += 1 para o laço avançar e terminar.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Pressurizando os Dutos",
                    "paragrafos": [
                        "Os dutos de refrigeração da cidade precisam passar por ciclos de pressão controlados até atingirem o ponto seguro.",
                        "ARIA alerta: 'Sempre atualize a variável de controle dentro do while para o ciclo não ficar preso para sempre!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'passo = 1\nwhile passo <= 3:\n    print(f"Ciclo {passo} concluído")\n    passo += 1',
                },
            ],
        },
        {
            "titulo": "Recarga Até o Limite",
            "objetivo": "Use 'while' para simular o avanço de carga até um alvo e exiba o resultado.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 55,
            "sucesso": (
                "Banco de carga estabilizado! O sistema atingiu o alvo programado "
                "e encerrou o ciclo com segurança. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina uma variável inicial (ex.: carga_atual = 10) e use while carga_atual < 30:.",
                "Incremente a variável dentro do laço e exiba o status com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Enchendo o Reservatório Auxiliar",
                    "paragrafos": [
                        "O reservatório auxiliar está subindo aos poucos. Queremos que o controle continue rodando enquanto estiver abaixo da meta.",
                        "ARIA acompanha: 'Quando a condição do while deixar de ser verdadeira, o sistema segue em frente sozinho.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'nivel = 0\nwhile nivel < 3:\n    nivel += 1\n    print(f"Nível atual: {nivel}")',
                },
            ],
        },
    ],
}