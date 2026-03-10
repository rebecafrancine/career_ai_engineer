from llm.model_router import ModelRouter

router = ModelRouter()

class IndividualPlan:

    def run(self, feedback: str):

        prompt = f"""
Com base no seguinte feedback, sugira um plano de desenvolvimento individual (PDI).

As instruções são:
1. Defina seus objetivos:

Pense no que deseja desenvolver nos próximos meses. Pode ser uma habilidade comportamental, técnica ou uma competência que impacte seus resultados e crescimento.

2. Identifique as competências relacionadas:

Com os objetivos definidos, reflita sobre quais competências precisam ser desenvolvidas ou potencializadas para atingi-los.

3. Faça uma análise pessoal:

Entenda, dentro de cada competência, seus pontos fortes e seus pontos de desenvolvimento. Isso te ajudará a fazer escolhas mais assertivas.

4. Crie um plano com ações práticas e prazos definidos:

Pense em atividades reais do dia a dia que podem te ajudar a desenvolver aquela habilidade. Combine com sua liderança o “como” e o “quando”.

5. Estruture seu plano com base no método 70:20:10:

70%: experiências práticas (ex: projetos, reuniões, desafios)
20%: trocas com outras pessoas (ex: feedbacks, mentorias, 1:1s)
10%: estudos e formações (ex: leituras, cursos, workshops)

Exemplo prático de ações:
Objetivo: Aprimorar habilidades de comunicação
Competência a ser desenvolvida: Comunicação

Planos de ação:

Leitura do livro Comunicação Não-Violenta  – até  30/03/26
Conduzir reuniões da squad – 01/04/26 a 30/04/2026
Praticar escuta ativa em 1:1s – 01/05/2026 a 29/05/2026

Feedback:
{feedback}

Inclua entre 3 e 5 objetivos com seus planos de ação (em português BR):

Objetivo
Competência a ser desenvolvida
Planos de ação (2-4 ações)
"""

        result = router.route("planning", prompt)
        return {"result": result}