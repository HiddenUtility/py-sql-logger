from __future__ import annotations
from asyncio import Lock
from pathlib import Path


from ._logger import (
    SqlLogger,
    SqlLoggerWriteRecord,
    SqlLoggerReadRecords,
    SqlLoggerReadRecord,
)

class AsyncBaseModelLogger():
    """async lock ありの `SimpleBaseModelLogger`
    """

    def __init__(self,
                 data_path: Path,
                 ):

        self._logger = SqlLogger(data_path=data_path)
        self._lock = Lock()

    @staticmethod
    def conv_exception(e: Exception | str) -> str:
        return SqlLogger.conv_exception(e)

    async def get_recs(self,limit: int | None = None) -> SqlLoggerReadRecords:
        """if you use `BaseModelLoggerWriteRecord` when you write log.

        Example:
            logger = BaseModelLogger(Path('logs'))
            logger.info(BaseModelLoggerWriteRecord())
            recs = logger.get_sample_models()
        """
        async with self._lock:
            return self._logger.get_recs(limit=limit)

    async def get_models(self, limit: int | None = None) -> list[SqlLoggerReadRecord]:
        """if you use `BaseModelLoggerWriteRecord` when you write log.

        Example:
            logger = BaseModelLogger(Path('logs'))
            logger.info(BaseModelLoggerWriteRecord())
            recs = logger.get_sample_models()
        """
        async with self._lock:
            return self._logger.get_models(limit=limit)

    async def info(self,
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
        async with self._lock:
            self._logger.info(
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
        async with self._lock:
            self._logger.warn(
                model=model,
                id=id,
                label=label,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
            )

    async def error(self,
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
        async with self._lock:
            self._logger.error(
                model=model,
                id=id,
                path=path,
                name=name,
                label=label,
                msg=msg,
                status=status,
                count=count,
                value=value,
            )

    async def critical(self,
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
        async with self._lock:
            self._logger.critical(
                model=model,
                id=id,
                label=label,
                path=path,
                name=name,
                msg=msg,
                status=status,
                count=count,
                value=value,
            )
