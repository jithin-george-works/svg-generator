"""
Core Configuration Module

This module manages all application configuration using Pydantic Settings.
It supports environment variables, .env files, and validation.
"""
from functools import lru_cache
from typing import List, Optional
from pydantic import Field, validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings with validation and environment variable support."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )
    
    # LLM Provider Configuration
    DEFAULT_PROVIDER: str = Field(default="openrouter", description="Default LLM provider")
    ENABLE_PROVIDER_SWITCHING: bool = Field(default=True, description="Allow runtime provider switching")
    
    # OpenAI Configuration
    OPENAI_API_KEY: Optional[str] = Field(default=None, description="OpenAI API key")
    OPENAI_MODEL: str = Field(default="gpt-4", description="OpenAI model to use")
    OPENAI_MAX_TOKENS: int = Field(default=2000, description="Max tokens for OpenAI")
    OPENAI_TEMPERATURE: float = Field(default=0.7, description="Temperature for OpenAI")
    
    # OpenRouter Configuration
    OPENROUTER_API_KEY: Optional[str] = Field(default=None, description="OpenRouter API key")
    OPENROUTER_MODEL: str = Field(default="meta-llama/llama-3.1-8b-instruct:free", description="OpenRouter model")
    OPENROUTER_MAX_TOKENS: int = Field(default=2000, description="Max tokens for OpenRouter")
    OPENROUTER_TEMPERATURE: float = Field(default=0.7, description="Temperature for OpenRouter")
    
    # Ollama Configuration
    OLLAMA_BASE_URL: str = Field(default="http://localhost:11434", description="Ollama base URL")
    OLLAMA_MODEL: str = Field(default="llama3.1:8b", description="Ollama model to use")
    OLLAMA_MAX_TOKENS: int = Field(default=2000, description="Max tokens for Ollama")
    OLLAMA_TEMPERATURE: float = Field(default=0.7, description="Temperature for Ollama")
    
    # Server Configuration
    HOST: str = Field(default="0.0.0.0", description="Server host")
    PORT: int = Field(default=8000, description="Server port")
    DEBUG: bool = Field(default=False, description="Debug mode")
    LOG_LEVEL: str = Field(default="INFO", description="Logging level")
    WORKERS: int = Field(default=1, description="Number of workers")
    
    # Security Settings
    SECRET_KEY: str = Field(default="change-me-in-production", description="Secret key for security")
    ALLOWED_HOSTS: List[str] = Field(default=["localhost", "127.0.0.1"], description="Allowed hosts")
    ALLOWED_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://127.0.0.1:3000"], 
        description="CORS allowed origins"
    )
    
    # Cache Configuration
    REDIS_URL: str = Field(default="redis://localhost:6379", description="Redis URL for caching")
    CACHE_TTL: int = Field(default=3600, description="Cache TTL in seconds")
    ENABLE_CACHING: bool = Field(default=True, description="Enable caching")
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = Field(default=60, description="Rate limit per minute")
    RATE_LIMIT_PER_HOUR: int = Field(default=1000, description="Rate limit per hour")
    
    # Database Configuration
    DATABASE_URL: str = Field(default="sqlite:///./svg_generator.db", description="Database URL")
    DATABASE_POOL_SIZE: int = Field(default=10, description="Database pool size")
    
    # Monitoring
    PROMETHEUS_ENABLED: bool = Field(default=False, description="Enable Prometheus metrics")
    PROMETHEUS_PORT: int = Field(default=9090, description="Prometheus metrics port")
    SENTRY_DSN: Optional[str] = Field(default=None, description="Sentry DSN for error tracking")
    
    # SVG Generation Settings
    MAX_SVG_SIZE: int = Field(default=1000000, description="Maximum SVG size in bytes")
    DEFAULT_VIEWBOX: str = Field(default="0 0 400 300", description="Default SVG viewBox")
    ENABLE_SVG_VALIDATION: bool = Field(default=True, description="Enable SVG validation")
    ENABLE_SVG_SANITIZATION: bool = Field(default=True, description="Enable SVG sanitization")
    
    # File Storage
    UPLOAD_DIR: str = Field(default="uploads/", description="Upload directory")
    MAX_FILE_SIZE: int = Field(default=10485760, description="Max file size in bytes")
    ALLOWED_FILE_TYPES: List[str] = Field(default=["svg", "png", "jpg", "jpeg"], description="Allowed file types")
    
    @validator("LOG_LEVEL")
    def validate_log_level(cls, v):
        """Validate log level."""
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"LOG_LEVEL must be one of: {valid_levels}")
        return v.upper()
    
    @validator("DEFAULT_PROVIDER")
    def validate_provider(cls, v):
        """Validate default provider."""
        valid_providers = ["openai", "openrouter", "ollama"]
        if v.lower() not in valid_providers:
            raise ValueError(f"DEFAULT_PROVIDER must be one of: {valid_providers}")
        return v.lower()
    
    @validator("OPENAI_TEMPERATURE", "OPENROUTER_TEMPERATURE", "OLLAMA_TEMPERATURE")
    def validate_temperature(cls, v):
        """Validate temperature values."""
        if not 0.0 <= v <= 2.0:
            raise ValueError("Temperature must be between 0.0 and 2.0")
        return v
    
    @validator("PORT")
    def validate_port(cls, v):
        """Validate port number."""
        if not 1 <= v <= 65535:
            raise ValueError("PORT must be between 1 and 65535")
        return v
    
    def get_provider_config(self, provider: str) -> dict:
        """Get configuration for a specific provider."""
        provider = provider.lower()
        
        if provider == "openai":
            return {
                "api_key": self.OPENAI_API_KEY,
                "model": self.OPENAI_MODEL,
                "max_tokens": self.OPENAI_MAX_TOKENS,
                "temperature": self.OPENAI_TEMPERATURE,
            }
        elif provider == "openrouter":
            return {
                "api_key": self.OPENROUTER_API_KEY,
                "model": self.OPENROUTER_MODEL,
                "max_tokens": self.OPENROUTER_MAX_TOKENS,
                "temperature": self.OPENROUTER_TEMPERATURE,
            }
        elif provider == "ollama":
            return {
                "base_url": self.OLLAMA_BASE_URL,
                "model": self.OLLAMA_MODEL,
                "max_tokens": self.OLLAMA_MAX_TOKENS,
                "temperature": self.OLLAMA_TEMPERATURE,
            }
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    def validate_provider_config(self, provider: str) -> bool:
        """Validate that a provider is properly configured."""
        try:
            config = self.get_provider_config(provider)
            
            if provider == "openai":
                return bool(config["api_key"])
            elif provider == "openrouter":
                return bool(config["api_key"])
            elif provider == "ollama":
                return bool(config["base_url"])
            
            return False
        except (ValueError, KeyError):
            return False


@lru_cache()
def get_settings() -> Settings:
    """Get cached application settings."""
    return Settings()