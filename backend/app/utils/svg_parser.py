"""
Helper functions for SVG processing.
"""

import xml.etree.ElementTree as ET

def validate_svg(svg_code: str) -> bool:
    """
    Checks if the provided string is a valid SVG.
    Returns True if valid, False otherwise.
    """
    try:
        tree = ET.fromstring(svg_code)
        return tree.tag.endswith("svg")
    except ET.ParseError:
        return False


def clean_svg(svg_code: str) -> str:
    """
    Cleans SVG code without altering namespaces:
    - Removes unnecessary leading/trailing whitespace
    - Preserves original element names and namespaces
    """
    lines = svg_code.splitlines()
    cleaned = "\n".join(line.strip() for line in lines if line.strip())
    return cleaned


def wrap_svg(content: str, width: int = 500, height: int = 500) -> str:
    """
    Wraps content in a complete <svg> tag if not already wrapped.
    Preserves namespaces and avoids unwanted prefixes.
    """
    if "<svg" in content:
        return content 
    return f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">{content}</svg>'
