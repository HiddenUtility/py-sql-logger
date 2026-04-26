from __future__ import annotations

import sqlite3
from .constants import (
    LogLevel,
    SLQ_CREATE_TABLE,
)
from typing import Any
from pathlib import Path
from traceback import format_exception

from ._recs import (
    SqlLoggerWriteRecord,
    SqlLoggerRecord,    
    SqlLoggerReadRecords,
    SqlLoggerReadRecord,
)




class SqlLogger():
    """SqlLoggerを sqlite3 ログとして書き出す

    """

    def __init__(self,
                 data_path: Path,
                 ):
        self._dest = data_path
        if not self._dest.exists():
            self._dest.parent.mkdir(parents=True, exist_ok=True)
            with sqlite3.connect(self._dest) as conn:
                cur = conn.cursor()
                cur.execute(SLQ_CREATE_TABLE)
                conn.commit()

    @staticmethod
    def conv_exception(e: Exception|str) -> str:
        if isinstance(e, Exception):
            return '\n'.join(format_exception(e))
        return e

    def get_data(self,
                 limit: int | None = None,
                 ) -> list[dict[str, Any]]:
        """get logs data"""
        limit_s = f'LIMIT {limit}' if limit is not None else ''
        with sqlite3.connect(self._dest) as conn:
            cur = conn.cursor()
            cur.execute(f'SELECT * FROM logs order by timestamp desc {limit_s}')
            rows = cur.fetchall()
            columns = [col[0] for col in cur.description]
        data = [dict(zip(columns, row)) for row in rows]
        return data

    def get_models(self, limit: int | None = None,) -> list[SqlLoggerReadRecord]:

        data = self.get_data(limit)
        return [SqlLoggerReadRecord.model_validate(m) for m in data]
    
    def get_recs(self, limit: int | None = None,) -> SqlLoggerReadRecords:

        models = self.get_models( limit)
        return SqlLoggerReadRecords(
            data=models,
            total=len(models),
        )


    def info(self,
             id: str = '',
             name: str = '',
             label:str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerWriteRecord| None = None,
             ) -> None:
        """一般レベルで書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to False.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerWriteRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self._write(model,
                    level=LogLevel.INFO,
                    )

    def warn(self,
             id: str = '',
             name: str = '',
             label:str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerWriteRecord| None = None,
             ) -> None:
        """警告を書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerWriteRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self._write(model,
                    level=LogLevel.WARN,
                    )

    def error(self,
             id: str = '',
             name: str = '',
             label:str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerWriteRecord| None = None,
              ) -> None:
        """一般エラーを書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerWriteRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self._write(model,
                    level=LogLevel.ERROR,
                    )

    def critical(self,
             id: str = '',
             name: str = '',
             label:str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerWriteRecord| None = None,
                 ) -> None:
        """重大エラーを書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerWriteRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self._write(model,
                    level=LogLevel.CRIT,
                    )

    def _write(self,
                model: SqlLoggerWriteRecord,
                level=LogLevel.INFO,
                ) -> None:


        model = SqlLoggerRecord(
            level=level.value,
            **model.model_dump()
        )


        with sqlite3.connect(self._dest) as conn:
            cur = conn.cursor()
            cur.execute(
                f'''
INSERT INTO logs (
    level,
    count,
    value,
    id,
    status,
    name,
    label,
    path,
    msg
)

VALUES (
    '{model.level}',
    {model.count if model.count is not None else 'NULL'},
    {model.value if model.value is not None else 'NULL'},
    '{model.id}',
    '{model.status}',
    '{model.name}',
    '{model.label}',
    '{model.path}',
    '{model.msg}'
);
                '''
                )
