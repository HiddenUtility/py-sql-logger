from __future__ import annotations

from datetime import datetime, timedelta
from pprint import pprint
import sqlite3
from .constants import (
    SqlLogLevel,
    INIT_QUERIES,
)
from typing import Any
from pathlib import Path
from traceback import format_exception

from ._recs import (
    SqlLoggerRequestRecord,
    SqlLoggerRecord,
    SqlLoggerRecords,
)


class SqlLogger():
    """SqlLoggerを sqlite3 ログとして書き出す

    - 1000 件で 10秒ぐらいのスピードなので，速度きになるひとは queueなど別途設けて，別スレッドで書き込むことを進める

    """

    def __init__(self,
                 data_path: Path,
                 debug=False
                 ):
        self._dest = data_path
        self._debug = debug
        self._initialize()

    def _initialize(self):
        if not self._dest.exists():
            self._dest.parent.mkdir(parents=True, exist_ok=True)
            with sqlite3.connect(self._dest) as conn:
                cur = conn.cursor()
                for q in INIT_QUERIES:
                    cur.execute(q)
                conn.commit()

    @staticmethod
    def conv_exception(e: Exception | str) -> str:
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
            cur.execute(
                f'SELECT * FROM logs order by timestamp desc {limit_s};')
            rows = cur.fetchall()
            columns = [col[0] for col in cur.description]
        data = [dict(zip(columns, row)) for row in rows]

        return data

    def get_models(self, limit: int | None = None,) -> list[SqlLoggerRecord]:

        data = self.get_data(limit)
        return [SqlLoggerRecord.model_validate(m) for m in data]

    def get_recs(self, limit: int | None = None,) -> SqlLoggerRecords:

        models = self.get_models(limit)
        return SqlLoggerRecords(
            data=models,
            total=len(models),
        )

    def info(self,
             id: str = '',
             name: str = '',
             label: str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerRequestRecord | None = None,
             ) -> None:
        """一般レベルで書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to False.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerRequestRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self.write(model,
                   level=SqlLogLevel.INFO,
                   )

    def warn(self,
             id: str = '',
             name: str = '',
             label: str = '',
             msg: str = '',
             status: str = '',
             path: str = '',
             count: int | None = None,
             value: float | None = None,
             model: SqlLoggerRequestRecord | None = None,
             ) -> None:
        """警告を書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerRequestRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self.write(model,
                   level=SqlLogLevel.WARN,
                   )

    def error(self,
              id: str = '',
              name: str = '',
              label: str = '',
              msg: str = '',
              status: str = '',
              path: str = '',
              count: int | None = None,
              value: float | None = None,
              model: SqlLoggerRequestRecord | None = None,
              ) -> None:
        """一般エラーを書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerRequestRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self.write(model,
                   level=SqlLogLevel.ERROR,
                   )

    def critical(self,
                 id: str = '',
                 name: str = '',
                 label: str = '',
                 msg: str = '',
                 status: str = '',
                 path: str = '',
                 count: int | None = None,
                 value: float | None = None,
                 model: SqlLoggerRequestRecord | None = None,
                 ) -> None:
        """重大エラーを書き込み

        Args:
            debug (bool, optional): printするかどうか. Defaults to True.
            out (bool, optional): ファイルとして出力する。. Defaults to True.
        """
        if model is None:
            model = SqlLoggerRequestRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        self.write(model,
                   level=SqlLogLevel.CRIT,
                   )

    def write(self,
              model: SqlLoggerRequestRecord,
              level=SqlLogLevel.INFO,
              ) -> None:

        query = self.generate_insert_query(model=model, level=level)
        self.commit([query])

    def generate_insert_query(self,
                              id: str = '',
                              name: str = '',
                              label: str = '',
                              msg: str = '',
                              status: str = '',
                              path: str = '',
                              count: int | None = None,
                              value: float | None = None,
                              model: SqlLoggerRequestRecord | None = None,
                              level=SqlLogLevel.INFO,
                              ) -> str:
        if model is None:
            model = SqlLoggerRequestRecord(
                id=id,
                name=name,
                label=label,
                msg=msg,
                status=status,
                path=path,
                count=count,
                value=value,
            )
        model = SqlLoggerRecord(
            timestamp=datetime.now(),
            level=level.value,
            **model.model_dump()
        )
        if self._debug:
            pprint(model.model_dump())

        query = f'''
INSERT INTO logs (
    timestamp,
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
    '{model.timestamp}',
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

        return query

    def del_old_logs(self, days=0):
        if days <= 0:
            return
        border = datetime.now() - timedelta(days=days)
        query = f"DELETE FROM logs WHERE timestamp < '{border}'"
        self.commit([query])

    def commit(self, queries: list[str]):
        """自分でクエリを作って更新する
        所詮loggerなのでこれが原因で止めたくない

        """
        try:
            with sqlite3.connect(self._dest) as conn:
                cur = conn.cursor()
                for q in queries:
                    cur.execute(q)
                conn.commit()
        except Exception as e:
            print(f'{e.__class__.__name__}:{e}')
