from pydantic import BaseModel,Field

class SVGResponse(BaseModel):
    svg: str = Field(..., description="The generated or modified SVG code.")
