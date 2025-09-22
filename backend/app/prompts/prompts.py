class PromptTemplates:
    """
    Collection of prompt templates for generating and modifying SVG code.
    These templates enforce strict SVG-only responses from the LLM.
    """

    @staticmethod
    def generate_svg(instructions: str) -> dict:
        """
        Prompt template for generating a fresh SVG.

        Args:
            instructions (str): Description of the SVG to generate.

        Returns:
            dict: Contains 'system' and 'user' messages for the LLM.
        """
        return {
            "system": (
                "You are an assistant that outputs ONLY raw SVG markup (no explanation, "
                "no markdown, no code fences). The SVG must be a complete "
                "<svg ...>...</svg> string. Use width=800 and height=600 by default. "
                "If asked to include colors, shapes, or sizes, follow the instructions exactly. "
                "Always return only the SVG XML."
            ),
            "user": f"Create an SVG with the following instructions:\n{instructions}",
        }

    @staticmethod
    def modify_svg(svg_code: str, instructions: str) -> dict:
        """
        Prompt template for modifying an existing SVG.

        Args:
            svg_code (str): The current SVG code to modify.
            instructions (str): Instructions describing the modifications.

        Returns:
            dict: Contains 'system' and 'user' messages for the LLM.
        """
        return {
            "system": (
                "You are an assistant that modifies existing SVG markup. "
                "Output ONLY the modified SVG code (no explanation, markdown, or code fences). "
                "Ensure the result is a valid, complete <svg ...>...</svg> element. "
                "Preserve existing attributes unless explicitly instructed to change them. "
                "Default canvas size is width=800 and height=600 if not specified."
            ),
            "user": (
                f"Here is the current SVG code:\n{svg_code}\n\n"
                f"Apply the following modifications:\n{instructions}"
            ),
        }
