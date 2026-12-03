import json
import geci_test_tools as gtt

from geci_caller.files_and_buffer_helpers import write_response_as_json


def test_write_response_as_json(tmp_path):
    j_string = '{"name": "Alice", "languages": ["English", "Spanish"]}'

    output_path = tmp_path / "json_content.json"
    gtt.if_exist_remove(output_path)
    json_content = json.loads(j_string)
    write_response_as_json(output_path, json_content)
    gtt.assert_exist(output_path)
    assert output_path.read_text() == (
        "{\n"
        '  "name": "Alice",\n'
        '  "languages": [\n'
        '    "English",\n'
        '    "Spanish"\n'
        "  ]\n"
        "}"
    )
    gtt.if_exist_remove(output_path)
