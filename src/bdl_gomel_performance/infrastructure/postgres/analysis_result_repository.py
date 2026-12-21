"""Persistence for completed analysis results."""

from dataclasses import asdict
from uuid import UUID

from sqlalchemy import RowMapping, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncEngine

from bdl_gomel_performance.domain.entities.analysis_result import AnalysisResult
from bdl_gomel_performance.domain.value_objects.topic import Topic
from bdl_gomel_performance.domain.value_objects.toxicity_level import ToxicityLevel
from bdl_gomel_performance.infrastructure.postgres.models import analysis_results


class PostgresAnalysisResultRepository:
    """Store analysis runs against their original chat messages."""

    def __init__(self, engine: AsyncEngine) -> None:
        """Use the shared Postgres engine."""
        self._engine = engine

    async def add(self, result: AnalysisResult) -> AnalysisResult:
        """Insert a result once and return the stored version on replay."""
        statement = (
            insert(analysis_results)
            .values(
                result_id=result.result_id,
                message_id=result.message_id,
                toxicity_level=result.toxicity_level.level,
                toxicity_level_score=result.toxicity_level.score,
                toxicity_score=result.toxicity_score,
                topics=[asdict(topic) for topic in result.topics],
                analyzed_at=result.analyzed_at,
                provider=result.provider,
            )
            .on_conflict_do_nothing(index_elements=[analysis_results.c.result_id])
        )
        query = select(analysis_results).where(
            analysis_results.c.result_id == result.result_id
        )
        async with self._engine.begin() as connection:
            await connection.execute(statement)
            saved = await connection.execute(query)
            return self._to_result(saved.mappings().one())

    async def get_by_id(self, result_id: UUID) -> AnalysisResult | None:
        """Find a result by ID, returning None when it is absent."""
        query = select(analysis_results).where(
            analysis_results.c.result_id == result_id
        )
        async with self._engine.connect() as connection:
            result = await connection.execute(query)
            row = result.mappings().one_or_none()
        return self._to_result(row) if row is not None else None

    @staticmethod
    def _to_result(row: RowMapping) -> AnalysisResult:
        """Rehydrate a domain analysis result from its Postgres row."""
        return AnalysisResult(
            result_id=row.result_id,
            message_id=row.message_id,
            toxicity_level=ToxicityLevel(row.toxicity_level, row.toxicity_level_score),
            toxicity_score=row.toxicity_score,
            topics=tuple(Topic(**topic) for topic in row.topics),
            analyzed_at=row.analyzed_at,
            provider=row.provider,
        )
