import json
from jsonschema import validate

def validate_schema(response, schema_path):
    schema = json.load(open(schema_path))
    validate(instance=response.json(), schema=schema)
