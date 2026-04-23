import logging
import subprocess
import time
import schedule

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def run_pipeline():
    logging.info("Iniciando execução agendada do pipeline")

    result = subprocess.run(["python", "scripts/run_pipeline.py"])

    if result.returncode != 0:
        logging.error("Pipeline agendado falhou com código: %s", result.returncode)
        return

    logging.info("Pipeline agendado finalizado com sucesso")


def main():
    schedule.every(5).minutes.do(run_pipeline)

    logging.info("Scheduler iniciado. Intervalo: 5 minutos")
    run_pipeline()

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()