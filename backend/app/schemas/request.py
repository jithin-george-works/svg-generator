from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(
        ..., description="A text prompt describing the desired SVG image."
    )
    model: str = Field(..., description="The model to use for generating the SVG.")
    api_key: str = Field(..., description="API key for authentication.")
    provider: str = Field(
        "openrouter", description="The LLM provider to use (default: openrouter)."
    )
    use_memory: bool = Field(False, description="Whether to use conversation memory.")


class ModifyRequest(BaseModel):
    svg_code: str = Field(..., description="The existing SVG code to be modified.")
    instructions: str = Field(..., description="Instructions for modifying the SVG.")
    model: str = Field(..., description="The model to use for modifying the SVG.")
    api_key: str = Field(..., description="API key for authentication.")
    provider: str = Field(
        "openrouter", description="The LLM provider to use (default: openrouter)."
    )
    use_memory: bool = Field(False, description="Whether to use conversation memory.")
