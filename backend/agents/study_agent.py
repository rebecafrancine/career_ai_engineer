from llm.model_router import ModelRouter

router = ModelRouter()

class StudyAgent:

    def run(self, profile: str):

        prompt = f"""
Crie um plano de estudos semanal baseado no perfil abaixo.

Perfil:
{profile}

REGRAS DE FORMATAÇÃO:

- Escreva em português do Brasil.
- Use Markdown.
- Separe cada semana com um título.
- Use listas com "-" para os conteúdos.
- NÃO escreva tudo em uma linha.
- NÃO use numeração como 1.1 1.2 1.3.
- Cada seção deve ficar em uma nova linha.

FORMATO OBRIGATÓRIO:

## Semana 1

Objetivo:
texto

Conteúdo de estudo:
- item
- item
- item

Projeto prático:
texto

Livros ou artigos indicados:
- item
- item


## Semana 2

(repita o mesmo formato)

Crie um plano de 4 semanas.
"""

        result = router.route("planning", prompt)

        return {"result": result}