from llm.model_router import ModelRouter

router = ModelRouter()

class ProjectAgent:

    def run(self, profile: str):

        prompt = f"""
Sugira 3 projetos práticos para desenvolvimento profissional.

Perfil:
{profile}

Para cada projeto inclua (em português BR):

Nome
Objetivo
Stack tecnológica
Arquitetura sugerida
"""

        result = router.route("generation", prompt)
        return {"result": result}