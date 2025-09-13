# json_format_util.py

import json
import os
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
class JSONFormatUtil:
    def __init__(self, template_path: str = None):
        self.template_path = template_path
        self.template = self._load_template()

    def _load_template(self) -> Dict[str, Any]:
        if not self.template_path or not os.path.exists(self.template_path):
            # Return default template structure if file doesn't exist
            return {
                "data": {},
                "messageId": "",
                "timestamp": 0
            }

        with open(self.template_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def generate_json(self, input_dict: Dict[str, Any]) -> Dict[str, Any]:
        result = json.loads(json.dumps(self.template))

        for key, value in input_dict.items():
            if key in result:
                # If key exists in root layer, update the value
                result[key] = value
            else:
                # Otherwise, add/update under 'data' node
                result["data"][key] = value

        return result

    def generate_json_string(self, input_dict: Dict[str, Any], indent: int = None) -> str:
        result = self.generate_json(input_dict)
        return json.dumps(result, indent=indent, ensure_ascii=False)

def create_json_formatter(template_path: str = None) -> JSONFormatUtil:
    return JSONFormatUtil(template_path)

def generate_formatted_json(input_dict: Dict[str, Any], template_path: str = None) -> Dict[str, Any]:
    formatter = JSONFormatUtil(template_path)
    return formatter.generate_json(input_dict)

def generate_formatted_json_string(input_dict: Dict[str, Any], template_path: str = None, indent: int = None) -> str:
    formatter = JSONFormatUtil(template_path)
    return formatter.generate_json_string(input_dict, indent)


# Example usage
if __name__ == "__main__":
    # Initialize with template file
    formatter = JSONFormatUtil("test_data/json_format_common.json")

    # Example 1: Update root level fields and add data fields
    input_data = {
        "messageId": "new-message-id-123",
        "status": "success",
        "user_id": 12345
    }

    result = formatter.generate_json(input_data)
    logger.info(json.dumps(result, indent=2))

    # Example 2: Using utility functions directly
    result_str = generate_formatted_json_string(
        {"messageId": "test-123", "payload": {"name": "test"}},
        "test_data/json_format_common.json",
        indent=2
    )
    logger.info(result_str)

