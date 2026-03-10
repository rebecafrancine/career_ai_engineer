from llm.groq_client import ask_llm


class ModelRouter:

    FAST_MODEL = "llama-3.1-8b-instant"
    REASONING_MODEL = "llama-3.3-70b-versatile"
    ANALYSIS_MODEL = "qwen/qwen3-32b"
    DECOMPOSITION_MODEL = "meta-llama/llama-4-maverick-17b-128e-instruct"
    REVIEW_MODEL = "meta-llama/llama-4-maverick-17b-128e-instruct"

    def route(self, task_type, prompt):

        if task_type == "planning":
            model = self.REASONING_MODEL

        elif task_type == "analysis":
            model = self.ANALYSIS_MODEL

        elif task_type == "generation":
            model = self.FAST_MODEL

        elif task_type == "decomposition":
            model = self.DECOMPOSITION_MODEL

        elif task_type == "review":
            model = self.REVIEW_MODEL

        else:
            model = self.FAST_MODEL

        return ask_llm(prompt, model=model)