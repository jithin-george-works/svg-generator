from fastapi import APIRouter
from app.schemas.request import GenerateRequest, ModifyRequest
from app.schemas.response import SVGResponse
from app.services.svg_service import generate_svg_service, modify_svg_service

router = APIRouter()


@router.post("/generate", response_model=SVGResponse)
async def generate_svg(req: GenerateRequest):
    """
    Endpoint to generate SVG from a text prompt.
    Delegates logic to the service layer.
    """
    svg = generate_svg_service(req)
    return svg


@router.post("/modify", response_model=SVGResponse)
async def modify_svg(req: ModifyRequest):
    """
    Endpoint to modify an existing SVG with instructions.
    Delegates logic to the service layer.
    """
    svg = modify_svg_service(req)
    return svg
