# run_test.py
import subprocess
import sys
import os
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
def run_tests(case_tag=None):
    reports_dir = "reports/behave"

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_report_file = os.path.join(reports_dir, f"test_report_{timestamp}.json")

    cmd = [
        sys.executable, "-m", "behave",
        "--format", "json",
        "--outfile", json_report_file,
        "--format", "pretty"
    ]
    if case_tag:
        cmd.extend(["--tags", case_tag])

    logger.info(f"executing command: {' '.join(cmd)}")
    logger.info(f"Json report file: {json_report_file}")

    try:
        result = subprocess.run(cmd, capture_output=False, text=True)

        if result.returncode == 0:
            logger.info("Test execution succeeded!")
        else:
            logger.info("Test execution failed!")

        if os.path.exists(json_report_file):
            file_size = os.path.getsize(json_report_file)
            logger.info(f"Json report generated: {json_report_file} (size: {file_size} bytes)")
        else:
            logger.info(f"warning: Json report not found: {json_report_file}")

        return result.returncode

    except Exception as e:
        logger.info(f"Error in main execution: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
