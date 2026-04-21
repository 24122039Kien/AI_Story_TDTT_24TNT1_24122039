from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class GenerationRequest:
    system_prompt: str
    user_prompt: str
    temperature: float = 0.8
    max_tokens: int = 700
    extra: Optional[Dict[str, Any]] = None


@dataclass
class GenerationResponse:
    text: str
    model_name: str
    raw: Optional[Dict[str, Any]] = None


class BaseTextModelProvider(ABC):
    @abstractmethod
    def generate(self, request: GenerationRequest) -> GenerationResponse:
        raise NotImplementedError