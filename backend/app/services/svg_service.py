"""
Service layer for SVG generation and modification.
This is where we call external LLMs (OpenRouter, Azure OpenAI).
"""

from app.schemas.request import GenerateRequest, ModifyRequest
from app.schemas.response import SVGResponse
from app.utils.svg_parser import validate_svg, clean_svg, wrap_svg
from app.services.llm_provider import LLMProvider


def generate_svg_service(req: GenerateRequest) -> SVGResponse:
    """
    Generate an SVG string from a text prompt.
    Currently returns dummy SVG, validated and wrapped.
    """
    raw_svg=LLMProvider(
        provider=req.provider,
        model=req.model,
        api_key=req.api_key,
        use_memory=req.use_memory,
    ).run(instructions=req.prompt, request_type="generate")
    svg_code = wrap_svg(raw_svg)
    svg_code = clean_svg(svg_code)

    if not validate_svg(svg_code):
        raise ValueError("Generated SVG is invalid.")

    return SVGResponse(svg=svg_code)


def modify_svg_service(req: ModifyRequest) -> SVGResponse:
    """
    Modify an existing SVG string with given instructions.
    Currently returns dummy modified SVG, validated and cleaned.
    """
    raw_svg=LLMProvider(
        provider=req.provider,
        model=req.model,
        api_key=req.api_key,
        use_memory=req.use_memory,
    ).run(instructions=req.instructions, request_type="modify", svg_code=req.svg_code)
    svg_code = wrap_svg(raw_svg)
    svg_code = clean_svg(svg_code)

    if not validate_svg(svg_code):
        raise ValueError("Modified SVG is invalid.")

    return SVGResponse(svg=svg_code)
