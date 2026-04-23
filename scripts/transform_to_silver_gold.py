import logging
from pathlib import Path

from db import get_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def run_sql_file(conn, sql_path: str):
    sql = Path(sql_path).read_text(encoding="utf-8")

    with conn.cursor() as cur:
        cur.execute(sql)

    logging.info("SQL executado com sucesso: %s", sql_path)


def main():
    conn = get_connection()
    conn.autocommit = False

    try:
        run_sql_file(conn, "sql/03_transform_to_silver_gold.sql")
        conn.commit()
        logging.info("Transformação silver/gold finalizada com sucesso")
    except Exception as exc:
        conn.rollback()
        logging.exception("Erro na transformação silver/gold: %s", exc)
        raise SystemExit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    main()