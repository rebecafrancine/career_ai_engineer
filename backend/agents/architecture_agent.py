from llm.model_router import ModelRouter

router = ModelRouter()

class ArchitectureAgent:

    def run(self, architecture: str):

        prompt = f"""
Revise a arquitetura de dados abaixo.

Arquitetura:
{architecture}

Retorne somente as seguintes informações em português BR:

Pontos fortes
Riscos
Melhorias sugeridas
Boas práticas recomendadas
"""

        result = router.route("review", prompt)

        return {"result": result}