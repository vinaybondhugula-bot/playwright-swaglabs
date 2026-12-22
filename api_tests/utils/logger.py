import logging

logging.basicConfig(
    filename="api_tests/logs/api_tests.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger(__name__)