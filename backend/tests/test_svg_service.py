import pytest
from app.services.svg_service import generate_svg_service, modify_svg_service
from app.schemas.request import GenerateRequest, ModifyRequest

def test_generate_svg_service():
    req = GenerateRequest(prompt="Hello SVG",model="test-model",api_key="test-key")
    response = generate_svg_service(req)
    
    assert response.svg is not None
    assert "svg" in response.svg
    assert "Hello SVG" in response.svg


def test_modify_svg_service():
    req = ModifyRequest(svg_code="<svg></svg>", instructions="Add circle", model="test-model", api_key="test-key")
    response = modify_svg_service(req)
    
    assert response.svg is not None
    assert "svg" in response.svg
    assert "Modified: Add circle" in response.svg


def test_generate_svg_invalid_prompt():
    # You could add a test to simulate invalid output from service
    req = GenerateRequest(prompt="",model="test-model",api_key="test-key")
    response = generate_svg_service(req)
    assert "svg" in response.svg
