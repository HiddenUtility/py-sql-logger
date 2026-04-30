

from pathlib import Path
from src.logger import SqlLogger,SqlLoggerRecord

def main():
    data_path = Path('./dist/logs.db')
    data_path.unlink(missing_ok=True)
    logger = SqlLogger(data_path=data_path)

    logger.info(msg='This is an info message')

    recs = logger.get_recs()
    log_recs :list[SqlLoggerRecord] = []
    for rec in recs.data:
        data = rec.model_dump()
        log_recs.append(SqlLoggerRecord(**data))

    data_path = Path('./dist/logs2.db')
    data_path.unlink(missing_ok=True)
    logger2 = SqlLogger(data_path=data_path)
    logger2.write(log_recs)

    recs = logger2.get_recs()
    for rec in recs.data:
        print(rec)

if __name__ == '__main__':
        main()