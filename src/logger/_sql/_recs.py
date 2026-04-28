from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    alias_generators,
    field_validator,
    field_serializer,
)


class _RecordBase(BaseModel):

    model_config = ConfigDict(
        alias_generator=alias_generators.to_camel,
        validate_by_name=True,
        serialize_by_alias=True,
        extra='ignore',
        frozen=True,
    )


class SqlLoggerRequestRecord(_RecordBase):
    """サンプル"""
    id: str = ''
    name: str = ''
    msg: str = ''
    status: str = ''
    label: str = ''
    path: str = ''
    count: int | None = None
    value: float | None = None


class SqlLoggerRecord(SqlLoggerRequestRecord):
    """サンプル"""
    timestamp: datetime
    level: str

    @field_serializer('timestamp')
    def serialize_timestamp(self, value: datetime) -> str:
        return value.isoformat()

    @field_validator('timestamp')
    def validate_timestamp(cls, value: datetime | str) -> datetime:
        if isinstance(value, str):
            return datetime.fromisoformat(value)
        return value


class SqlLoggerRecords(_RecordBase):
    """サンプル"""
    total: int
    data: list[SqlLoggerRecord]
