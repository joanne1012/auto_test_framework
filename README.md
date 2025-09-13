markdown
# API Automation test framework

This project is an automation test framework based on Python and Behave. Support rest api testing and websocket testing.

## Project structure
```plaintext
api_test_framework/
├── features/                  
│   ├── environment.py         
│   ├── *.feature      
│   └── steps/
│       └── *_steps.py 
├── api_clients/                      
│   └── api_client.py                
├── config/                  
│   └── [settings].py           
├── reprorts/   
├── test_data/                           
├── requirements.txt          
└── run_tests.py             
```

## Environment Requirements

- Python 3.7 and higher
- pip

## Installation
create and activate a virtual environment:
```
python -m venv .venv
Windows:  .venv\Scripts\activate
macOS/Linux: source ./.venv/bin/activate
```
```bash
 pip install -r requirements.txt
 python -m pip install --upgrade pip
```
## Usage
run any of the following command under project root directory to execute the tests:

```bashbash
    python run_tests.py       #run all the tests in features folder
    python run_test.py demo   #run the tests with @tag=demo
```
To run the tests on feature file, use the following command:
```bashbash
    python -m behave features/candlestick-api-test.feature -f json -o reports/behave/report.json
```
To run the tests with tag, use the following command:
```bashbash
    behave -f json -o reports\behave\report.json --tags=demo --format=pretty
```
## Configuration
1. The project uses a configuration file to set up the test environment. The configuration file is located in the config directory.
2. Update test environment at config\application.yml or by system environment: TEST_ENV

## Reporting
1. The test results are output in reports/hehave report.json file.
2. The test logs can be found in reports/logs directory.
