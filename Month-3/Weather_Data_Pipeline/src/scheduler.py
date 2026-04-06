import schedule
import time
import logging
import os
from datetime import datetime

from config.config import LOGS_DIR
from src.etl_pipeline import run_etl_pipeline
from src.reporter import generate_report

# Ensure logs directory exists
os.makedirs(LOGS_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(LOGS_DIR, f"pipeline_{datetime.now().strftime('%Y%m%d')}.log")),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def job():
    logger.info("Starting scheduled job...")
    run_etl_pipeline()
    generate_report()
    logger.info("Scheduled job finished.")

def start_scheduler(interval_minutes=60):
    """
    Start the automated scheduler to run the pipeline at given intervals.
    """
    logger.info(f"Starting scheduler. Job will run every {interval_minutes} minutes.")
    
    # Run once immediately
    job()
    
    schedule.every(interval_minutes).minutes.do(job)
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user.")

if __name__ == "__main__":
    start_scheduler()
