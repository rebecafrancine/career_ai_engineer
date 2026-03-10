from llm.model_router import ModelRouter

router = ModelRouter()

class SkillAgent:

    def run(self, profile: str):

        prompt = f"""
Analise o perfil profissional abaixo.

Perfil:
{profile}

Retorne somente as seguintes informações em português BR:

1. Nível estimado (junior, pleno, senior)
2. Pontos fortes
3. Gaps técnicos
4. Recomendações de aprendizado
"""

        result = router.route("analysis", prompt)

        print(result)

        return {"result": result}