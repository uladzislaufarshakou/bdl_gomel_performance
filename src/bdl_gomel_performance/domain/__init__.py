"""Domain layer of the bdl-gomel-performance application.

Core domain model with no infrastructure dependencies: entities, value
objects, and abstract repository/service interfaces following the
Clean Architecture dependency rule.
"""

from bdl_gomel_performance.domain.entities.analysis_result import AnalysisResult
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.domain.services.bad_word_masker import BadWordMasker
from bdl_gomel_performance.domain.services.llm_provider import LLMProvider
from bdl_gomel_performance.domain.value_objects.topic import Topic
from bdl_gomel_performance.domain.value_objects.toxicity_level import ToxicityLevel

__all__: list = [
    "AnalysisResult",
    "BadWordMasker",
    "ChatMessage",
    "ChatMessageRepository",
    "LLMProvider",
    "Topic",
    "ToxicityLevel",
]
