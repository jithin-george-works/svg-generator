"""
Base LLM Provider Interface

This module defines the abstract base class for all LLM providers.
All provider implementations must inherit from this class.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from pydantic import BaseModel


class ProviderResponse(BaseModel):
    """Standard response format for all providers."""
    svg_code: str
    metadata: Dict[str, Any]
    success: bool
    error_message: Optional[str] = None


class ProviderConfig(BaseModel):
    """Base configuration for providers."""
    model: str
    max_tokens: int = 2000
    temperature: float = 0.7
    timeout: int = 30


class BaseLLMProvider(ABC):
    """
    Abstract base class for LLM providers.
    
    All provider implementations must inherit from this class and implement
    the required abstract methods.
    """
    
    def __init__(self, config: ProviderConfig):
        """
        Initialize the provider with configuration.
        
        Args:
            config: Provider configuration
        """
        self.config = config
        self.provider_name = self.__class__.__name__.lower().replace("provider", "")
    
    @abstractmethod
    async def generate_svg(
        self, 
        prompt: str, 
        style: str = "clean", 
        complexity: str = "medium",
        **kwargs
    ) -> ProviderResponse:
        """
        Generate SVG code from a text prompt.
        
        Args:
            prompt: Text description of the desired SVG
            style: Style preference (clean, colorful, technical, artistic)
            complexity: Complexity level (simple, medium, complex)
            **kwargs: Additional provider-specific parameters
            
        Returns:
            ProviderResponse containing SVG code and metadata
        """
        pass
    
    @abstractmethod
    async def validate_connection(self) -> bool:
        """
        Validate that the provider connection is working.
        
        Returns:
            True if connection is valid, False otherwise
        """
        pass
    
    @abstractmethod
    def get_available_models(self) -> List[str]:
        """
        Get list of available models for this provider.
        
        Returns:
            List of model names
        """
        pass
    
    def get_system_prompt(self, style: str, complexity: str) -> str:
        """
        Generate system prompt based on style and complexity.
        
        Args:
            style: Style preference
            complexity: Complexity level
            
        Returns:
            System prompt string
        """
        base_prompt = """You are an expert SVG developer and designer. Your task is to generate clean, valid SVG code based on user descriptions.

CRITICAL REQUIREMENTS:
1. Always return ONLY valid SVG markup wrapped in <svg> tags
2. Include proper viewBox attribute for scalability
3. Use semantic structure with meaningful element names
4. Add descriptive comments for complex elements
5. Ensure cross-browser compatibility
6. Use appropriate colors and styling inline
7. Keep code clean and well-formatted

SVG BEST PRACTICES:
- Use viewBox="0 0 width height" for responsiveness
- Include xmlns="http://www.w3.org/2000/svg" attribute
- Use appropriate stroke-width and fill properties
- Group related elements with <g> tags
- Add title and desc elements for accessibility
"""
        
        style_prompts = {
            "clean": "Focus on minimalist design with simple shapes and limited colors. Use clean lines and plenty of whitespace.",
            "colorful": "Use vibrant colors and gradients. Make the design visually appealing with rich color palettes.",
            "technical": "Create precise, engineering-style diagrams with consistent proportions and clear labeling.",
            "artistic": "Apply creative and expressive design elements with organic shapes and artistic flair."
        }
        
        complexity_prompts = {
            "simple": "Keep the design minimal with 3-5 main elements. Use basic shapes and simple structures.",
            "medium": "Include moderate detail with 5-10 elements. Balance simplicity with functional detail.",
            "complex": "Create detailed illustrations with 10+ elements. Include intricate details and sophisticated compositions."
        }
        
        style_instruction = style_prompts.get(style, style_prompts["clean"])
        complexity_instruction = complexity_prompts.get(complexity, complexity_prompts["medium"])
        
        return f"{base_prompt}\n\nSTYLE GUIDANCE: {style_instruction}\n\nCOMPLEXITY LEVEL: {complexity_instruction}\n\nReturn only the SVG code, no explanations or markdown formatting."
    
    def validate_svg(self, svg_code: str) -> bool:
        """
        Basic SVG validation.
        
        Args:
            svg_code: SVG code to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not svg_code.strip():
            return False
            
        # Check for basic SVG structure
        svg_code = svg_code.strip()
        if not (svg_code.startswith('<svg') and svg_code.endswith('</svg>')):
            return False
        
        # Check for required attributes
        if 'viewBox' not in svg_code:
            return False
            
        return True
    
    def extract_svg_from_response(self, response_text: str) -> str:
        """
        Extract SVG code from LLM response, handling markdown formatting.
        
        Args:
            response_text: Raw response from LLM
            
        Returns:
            Cleaned SVG code
        """
        response_text = response_text.strip()
        
        # Remove markdown code blocks if present
        if '```' in response_text:
            lines = response_text.split('\n')
            svg_lines = []
            in_code_block = False
            
            for line in lines:
                if line.strip().startswith('```'):
                    in_code_block = not in_code_block
                    continue
                if in_code_block or line.strip().startswith('<svg'):
                    svg_lines.append(line)
            
            response_text = '\n'.join(svg_lines).strip()
        
        # Find SVG start and end
        svg_start = response_text.find('<svg')
        svg_end = response_text.rfind('</svg>') + 6
        
        if svg_start != -1 and svg_end > svg_start:
            return response_text[svg_start:svg_end]
        
        return response_text
    
    def get_metadata(self, **kwargs) -> Dict[str, Any]:
        """
        Get provider metadata.
        
        Returns:
            Dictionary containing provider metadata
        """
        return {
            "provider": self.provider_name,
            "model": self.config.model,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
            **kwargs
        }