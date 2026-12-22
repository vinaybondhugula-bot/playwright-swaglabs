import logging, os

os.makedirs("api_tests/logs",exist_ok=True)
logging.basicConfig(
    filename="api_tests/logs/api_tests.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger(__name__)