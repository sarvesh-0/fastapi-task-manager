# app/logger.py
from loguru import logger
import sys

# Remove default logger
logger.remove()

# Add custom sink with detailed format
logger.add(
    sys.stdout,
    format="<level>{level}</level> | "
           "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "req_id={extra[request_id]} | "
           "<cyan>{name}</cyan>:<cyan>{function}</cyan> | "
           "{message} | args={extra[args]}",
    level="INFO"
)