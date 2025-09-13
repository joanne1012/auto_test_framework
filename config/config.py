# config/config.py

import os
import yaml
from utils.yaml_loader import load_multiple_yaml_files,get_value_by_path
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def load_configs():
    try:
        env = os.getenv('TEST_ENV', 'uat')
        config_dir = "config"
        if not os.path.exists(config_dir):
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            config_dir = os.path.join(base_dir, config_dir)

        config_files = [
            os.path.join(config_dir, f'{env}_env.yaml'),
            os.path.join(config_dir, 'api_config.yaml'),
            # os.path.join(config_dir, 'api_rdc_config.yaml')
        ]

        config_data = load_multiple_yaml_files(config_files)
        return config_data
    except Exception as e:
        logger.info(f"Error loading configuration files: {str(e)}")
        return None
def load_application_yaml_as_env():
    try:
        config_file = "application.yml"
        if not os.path.exists(config_file):
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            if 'config' in base_dir:
                config_file = os.path.join(base_dir, config_file)
            else:
                config_file = os.path.join(base_dir, 'config', config_file)
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                app_config = yaml.safe_load(f)

            _flatten_and_set_env_vars(app_config)
            logger.info(f"Loaded application config from {config_file} as environment variables")
        else:
            logger.info(f"Application config file {config_file} not found")
    except Exception as e:
        logger.info(f"Error loading application.yml: {str(e)}")

def _flatten_and_set_env_vars(config_data, prefix=''):
     for key, value in config_data.items():
        env_key = f"{prefix}{key}".upper().replace('-', '_').replace('.', '_')

        if isinstance(value, dict):
            _flatten_and_set_env_vars(value, f"{env_key}_")
        else:
            os.environ[env_key] = str(value) if value is not None else ''
            logger.info(f"Set environment variable: {env_key}={value}")

class Config:
    def __init__(self):
        load_application_yaml_as_env()
        self.config_data = load_configs()
        logger.info('the data i get from config files')
        logger.info(self.config_data)

    def get(self, key, default=None):
        value = get_value_by_path(self.config_data,key)
        return value

    @property
    def base_url(self):
        try:
            return self.config_data['api']['base_url']
        except KeyError:
            raise KeyError("base_url not found in config file under api section")

    @property
    def api_key(self):
        return os.getenv('API_KEY', self.config_data['api'].get('api_key'))

config = Config()



