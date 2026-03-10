from llm.model_router import ModelRouter

router = ModelRouter()

class DecomposerAgent:

    def run(self, project: str):

        prompt = f"""
Quebre o projeto abaixo em tarefas técnicas.

Projeto:
{project}

Retorne somente as seguintes informações em português BR:

Fases do projeto
Tarefas técnicas
Ordem de implementação
Nível de dificuldade da tarefa
"""

        result = router.route("decomposition", prompt)

        return {"result": result}