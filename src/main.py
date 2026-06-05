from extract import extract_data
from transform import transform_data
from validation import validate_data
from load import load_data
from report import generate_report
import logging 

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("pipeline Started")

df = extract_data()
logging.info(f"Extracted {len(df)} records")


df = transform_data(df)
logging.info("Transformation Completed")


validate_data(df)
logging.info("Validation Passed")


load_data(df)
logging.info("Data Loaded Successfully")
generate_report(df)

logging.info("Pipeline Completed")
print("Pipeline Completed Successfully")
