from __future__ import annotations
from asyncio import Lock, to_thread
from pathlib import Path


from ._logger import (
    SqlLogger,
    SqlLoggerRequestRecord,
    SqlLoggerRecords,
    SqlLoggerRecord,

)


class AsyncSqlLogger():
    """async lock ありの `SimpleBaseModelLogger`
    """

    def __init__(self,
                 data_path: Path,
                 debug=False,
                 ):

        self._logger = SqlLogger(data_path=data_path, debug=debug)
        self._lock = Lock()

    @property
    def base_logger(self) -> SqlLogger:
        """同期処理で使用したい場合"""
        return self._logger

    @staticmethod
    def conv_exception(e: Exception | str) -> str:
        return SqlLogger.conv_exception(e)

    async def get_recs(self, limit: int | None = None) -> SqlLoggerRecords:

        async with self._lock:
            return await to_thread(self._logger.get_recs, limit=limit)

    async def get_models(self, limit: int | None = None) -> list[SqlLoggerRecord]:

        async with self._lock:
            return await to_thread(self._logger.get_models, limit=limit)

    async def info(self,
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
        async with self._lock:
            await to_thread(
                self._logger.info,
                model=model,
                id=id,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
                label=label,
            )

    async def warn(self,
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
        async with self._lock:
            await to_thread(
                self._logger.warn,
                model=model,
                id=id,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
                label=label,
            )

    async def error(self,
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
        async with self._lock:
            await to_thread(
                self._logger.error,
                model=model,
                id=id,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
                label=label,
            )

    async def critical(self,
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
        async with self._lock:
            await to_thread(
                self._logger.critical,
                model=model,
                id=id,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
                label=label,
            )
