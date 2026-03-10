from llm.model_router import ModelRouter

router = ModelRouter()

class CareerAgent:

    def run(self, profile: str):

        prompt = f"""
Crie uma estratégia de carreira para o perfil abaixo.

Perfil:
{profile}

Estruture em:

0-6 meses
6-12 meses
12-24 meses

Inclua em portugês BR:
- tecnologias
- arquitetura
- habilidades técnicas
- liderança técnica
"""

        result = router.route("planning", prompt)

        return {"result": result}