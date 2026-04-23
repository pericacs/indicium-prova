import logging
import subprocess
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

STEPS = [
    ["python", "scripts/extract_api_to_postgres.py"],
    ["python", "scripts/transform_to_silver_gold.py"],
    ["python", "scripts/quality_check.py"],
]


def run_step(command):
    logging.info("Executando etapa: %s", " ".join(command))

    result = subprocess.run(command)

    if result.returncode != 0:
        logging.error("Etapa falhou: %s", " ".join(command))
        sys.exit(result.returncode)


def main():
    logging.info("Iniciando pipeline de dados")

    for step in STEPS:
        run_step(step)

    logging.info("Pipeline executado com sucesso")


if __name__ == "__main__":
    main()