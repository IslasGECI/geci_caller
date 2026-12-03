import io
import json


def read_file_as_buffer(file_path):
    with open(file_path, "rb") as file:
        buffer_file = io.BytesIO(file.read())
    return buffer_file


def write_response_content(output_path, response):
    with open(output_path, "wb") as out_file:
        out_file.write(response.content)


def write_response_as_json(output_path, response):
    json_content = response.json()
    xxwrite_response_as_json(output_path, json_content)


def xxwrite_response_as_json(output_path, json_content):
    with open(output_path, "w") as out_file:
        json.dump(json_content, out_file, indent=2)
