from enum import Enum, auto


class LogLevel(Enum):
    """ログレベル

    emerg : 実行不可能なエラー
    alert : 即時対応が必要
    crit : #致命的なエラー
    error : 一般エラー
    warn : 警告
    notice : 注意
    info  : 一般
    debug  : デバック
    """
    EMERG = 'emerg'
    ALERT = 'alert'
    CRIT = 'crit'
    ERROR = 'error'
    WARN = 'warn'
    NOTICE = 'notice'
    INFO = 'info'
    DEBUG = 'debug'


DATETIME_LABEL_PATTERN_14 = r"%Y%m%d%H%M%S"
"""yyyymmddHHMMSS"""

DATETIME_LABEL_PATTERN_PURE = r"%Y-%m-%d %H:%M:%S.%f"
"""yyyy-mm-dd HH:MM:SS"""

DATETIME_LABEL_PATTERN_SLASH = r"%Y/%m/%d %H:%M:%S"
"""yyyy/mm/dd HH:MM:SS"""

DATETIME_LABEL_PATTERN_DIR_NAME = r"%Y-%m-%d_%H-%M-%S"
"""yyyy-mm-dd HH-MM-SS"""

PAST_DATE_LABEL_PATTERN = r"%Y-%m-%d-%a"
"""YYYY-mm-dd-weekday"""

DATETIME_LABEL_FULL_PATTERN = r"%Y%m%d%H%M%S%f"
"""yyyymmddHHMMSSffffff"""

DATETIME_LABEL_FULL_PATTERN_DIR_NAME = r"%Y-%m-%d_%H-%M-%S-%f"
"""yyyy-mm-dd HH-MM-SS-ff"""

DATE_LABEL_PATTERN_PURE = r"%Y-%m-%d"
DATE_LABEL_PATTERN_SLASH = r"%Y/%m/%d"



SLQ_CREATE_TABLE = '''
CREATE TABLE logs (
    timestamp DATETIME DEFAULT (datetime('now', '+9 hours')),
    level TEXT DEFAULT 'info',
    count INTEGER DEFAULT NULL,
    value REAL DEFAULT NULL,
    id TEXT DEFAULT '',
    status TEXT DEFAULT '',
    name TEXT DEFAULT '',
    label TEXT DEFAULT '',
    path TEXT DEFAULT '',
    msg TEXT DEFAULT ''
);
'''

__all__ = [
    name for name in dir() if not name.startswith('_')
]  # type: ignore
