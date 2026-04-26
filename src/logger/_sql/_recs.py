from datetime import datetime

from pydantic import (BaseModel, Field, AliasChoices,
                      ConfigDict, alias_generators, field_validator)

class _RecordBase(BaseModel):

    model_config = ConfigDict(
        alias_generator=alias_generators.to_camel,
        validate_by_name=True,
        serialize_by_alias=True,
        extra='ignore',
        frozen=True,
    )


class SqlLoggerWriteRecord(_RecordBase):
    """サンプル"""
    id: str = ''
    name: str = ''
    msg: str = ''
    status: str = ''
    label: str = ''
    path: str = ''
    count: int | None = None
    value: float | None = None


class SqlLoggerRecord(SqlLoggerWriteRecord):
    """サンプル"""
    level: str

class SqlLoggerReadRecord(SqlLoggerRecord):
    """サンプル"""
    timestamp: datetime

class SqlLoggerReadRecords(_RecordBase):
    """サンプル"""
    total: int
    data: list[SqlLoggerReadRecord]