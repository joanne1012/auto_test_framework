import yaml
import os
import re
import logging

logger = logging.getLogger(__name__)

def load_yaml_file(file_path, existing_config=None):
    try:
        with open(file_path, 'r') as file:
            data = yaml.safe_load(file)
        if data and existing_config:
            data = substitute_variables(data, existing_config)
        return data
    except FileNotFoundError:
        raise FileNotFoundError(f"Configuration file {file_path} not found")
    except Exception as e:
        raise Exception(f"Error loading config file {file_path}: {str(e)}")

def substitute_variables(data, config_dict):
    if isinstance(data, str):
        # Find all variables in the format ${key}
        pattern = r'\$\{([^}]+)\}'
        matches = re.findall(pattern, data)

        # Substitute each variable
        result = data
        for match in matches:
            # Try to get value from environment first, then from config_dict
            value = os.getenv(match, get_value_by_path(config_dict, match))
            if value is not None:
                result = result.replace(f'${{{match}}}', str(value))
        return result
    elif isinstance(data, dict):
        # Recursively process dictionary values
        result = {}
        for key, value in data.items():
            result[key] = substitute_variables(value, config_dict)
        return result
    elif isinstance(data, list):
        # Recursively process list items
        result = []
        for item in data:
            result.append(substitute_variables(item, config_dict))
        return result
    else:
        # Return unchanged for other data types
        return data

def deep_merge(base_dict, override_dict):
    """
    Deep merge two dictionaries, with override_dict values taking precedence
    """
    for key, value in override_dict.items():
        if key in base_dict and isinstance(base_dict[key], dict) and isinstance(value, dict):
            deep_merge(base_dict[key], value)
        else:
            base_dict[key] = value

def load_multiple_yaml_files(file_paths):
    if not file_paths:
        return {}

    # Load the first file as the base configuration
    # logger.info("start to load yaml files " + file_paths[0])
    merged_config = load_yaml_file(file_paths[0])

    # Merge subsequent files, with later ones taking precedence
    for file_path in file_paths[1:]:
        # logger.info("yaml file " + file_paths[0])
        try:
            file_config = load_yaml_file(file_path, merged_config)
            if file_config:
                deep_merge(merged_config, file_config)
        except FileNotFoundError:
            # Continue if optional files are not found
            continue
        except Exception as e:
            raise Exception(f"Error loading config file {file_path}: {str(e)}")

    return merged_config

def get_value_by_path(data, path, separator='.'):
    if not isinstance(data, dict):
        return None

    keys = path.split(separator)
    current_data = data

    try:
        for key in keys:
            current_data = current_data[key]
        return current_data
    except (KeyError, TypeError):
        return None

def test_debug():
    try:
        from config.config import load_configs
        test_config = load_configs('uat')

        if test_config:
            logger.info("Loaded configuration from config.config:")
            logger.info(test_config)
            link = get_value_by_path(test_config, 'testAPIs.ship_order')
            logger.info("shipOder api link is " + str(link) if link else "ship-order not found")
    except Exception as e:
        logger.info(f"Error in main execution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    logger.info("start to debug test yaml_loader")
    test_debug()
