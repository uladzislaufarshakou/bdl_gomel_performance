"""Domain layer of the bdl-gomel-performance application.

Core domain model with no infrastructure dependencies: entities, value
objects, and abstract repository/service interfaces following the
Clean Architecture dependency rule.
"""

from .entities import AnalysisResult, ChatMessage
from .repositories import ChatMessageRepository
from .services import (
    BadWordMasker,
    IBadWordMasker,
    ILLMProvider,
    LLMProvider,
    LLMProviderError,
)
from .value_objects import Topic, ToxicityLevel

__all__: list = [
    "AnalysisResult",
    "BadWordMasker",
    "ChatMessage",
    "ChatMessageRepository",
    "IBadWordMasker",
    "ILLMProvider",
    "LLMProvider",
    "LLMProviderError",
    "Topic",
    "ToxicityLevel",
]
