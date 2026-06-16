class ContextBuilder:

    def build(
        self,
        history
    ):

        context = ""

        for item in history:

            context += (
                f"{item.role}: "
                f"{item.content}\n"
            )

        return context