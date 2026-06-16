from llm.openai_client import llm


class ModelFactory:

    @staticmethod
    def get_llm():

        return llm