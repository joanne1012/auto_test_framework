import os
import logging
import time
from behave.model import Scenario, Step
from behave.runner import Context
import sys
import datetime


log_dir = 'reports/logs'
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

if not logging.getLogger().hasHandlers():
    log_file = os.path.join(log_dir, 'test_rep' + datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + '.log')
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',  # 日志格式
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )
logger = logging.getLogger(__name__)

def before_all(context):
    logger.info("Starting test suite execution")

def before_feature(context, feature):
    feature.start_time = time.time()
    logger.info(f"Feature start time: {feature.start_time}")
    context.config.setup_logging()

def after_feature(context, feature):
    feature.end_time = time.time()
    if hasattr(feature, 'start_time'):
        duration = feature.end_time - feature.start_time
        logger.info(f"Feature end time: {feature.end_time}, Duration: {duration:.2f}s")
    else:
        logger.info(f"Feature end time: {feature.end_time}")

def before_scenario(context: Context, scenario: Scenario):
    scenario.start_time = time.time()

def after_scenario(context, scenario):
    scenario.end_time = time.time()
    if hasattr(context, 'ws_client') and context.ws_client:
        context.ws_client.close()

def before_step(context: Context, step: Step):
    step.start_time = time.time()

def after_step(context: Context, step: Step):
    step.end_time = time.time()
