# app/providers/llm_provider.py

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain.schema import HumanMessage, SystemMessage
from langchain.memory import ConversationBufferMemory
from app.prompts.prompts import PromptTemplates


class LLMProvider:
    def __init__(
        self, provider: str, model: str, api_key: str = None, use_memory: bool = False
    ):
        """
        provider: 'openai', 'anthropic', 'google', 'ollama', 'openrouter'
        model: model name for the provider
        api_key: API key for the provider (if required)
        use_memory: Whether to use conversation memory
        """
        self.provider = provider.lower()
        self.model = model
        self.api_key = api_key
        self.use_memory = use_memory

        # Initialize memory
        self.memory = (
            ConversationBufferMemory(memory_key="chat_history", return_messages=True)
            if use_memory
            else None
        )

        # Initialize LLM client
        if self.provider == "openai":
            self.llm = ChatOpenAI(model=self.model, api_key=self.api_key)
        elif self.provider == "anthropic":
            self.llm = ChatAnthropic(model=self.model, api_key=self.api_key)
        elif self.provider == "google":
            self.llm = ChatGoogleGenerativeAI(model=self.model, api_key=self.api_key)
        elif self.provider == "ollama":
            self.llm = ChatOllama(model=self.model)
        elif self.provider == "openrouter":
            self.llm = ChatOpenAI(
                model=self.model,
                api_key=self.api_key,
                base_url="https://openrouter.ai/api/v1",
            )
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def run(
        self, instructions: str, request_type: str = "generate", svg_code: str = None
    ) -> str:
        messages = []

        # Load past conversation from memory if enabled
        if self.use_memory and self.memory:
            messages.extend(
                self.memory.load_memory_variables({}).get("chat_history", [])
            )

        # Add system and user messages
        if request_type == "generate":
            prompts = PromptTemplates.generate_svg(instructions)

            messages.append(SystemMessage(content=prompts.get("system")))
            messages.append(HumanMessage(content=prompts.get("user")))
        elif request_type == "modify":
            prompts = PromptTemplates.modify_svg(svg_code, instructions)

            messages.append(SystemMessage(content=prompts.get("system")))
            messages.append(HumanMessage(content=prompts.get("user")))

        # Invoke LLM
        response = self.llm.invoke(messages)

        # Save to memory
        if self.use_memory and self.memory:
            self.memory.save_context({"input": instructions}, {"output": response.content})

        return response.content

    def clear_memory(self):
        if self.memory:
            self.memory.clear()
        return "Memory cleared."
