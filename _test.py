

from pathlib import Path
from src.logger import SqlLogger

def main():
    data_path = Path('./dist/logs.db')
    logger = SqlLogger(data_path=data_path)

    logger.info(msg='This is an info message')

    recs = logger.get_recs()
    for rec in recs.data:
        print(rec)

if __name__ == '__main__':
        main()