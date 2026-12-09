from decimal import Decimal
import json
from pathlib import Path
import pytest

pytestmark = pytest.mark.unit
FIXTURES = Path(__file__).resolve().parents[1] / 'fixtures/plotting_skill'


@pytest.mark.parametrize('name', ['scenarios', 'numeric-preservation', 'boundary-behavior'])
def test_evaluation_inputs_are_well_formed(name):
    document = json.loads((FIXTURES / f'{name}.json').read_text())
    assert document['schema_version'] == 1
    scenarios = document['scenarios']
    assert isinstance(scenarios, list) and scenarios
    ids = [case['id'] for case in scenarios]
    assert all(isinstance(value, str) and value.strip() for value in ids)
    assert len(set(ids)) == len(ids)
    for case in scenarios:
        assert isinstance(case['initial'], str) and case['initial'].strip()
        assert isinstance(case['followups'], list)
        assert all(isinstance(prompt, str) and prompt.strip() for prompt in case['followups'])
        if 'expected' in case:
            assert isinstance(case['expected'], list) and case['expected']
            assert all(isinstance(item, str) and item.strip() for item in case['expected'])
        if 'input_files' in case:
            assert isinstance(case['input_files'], dict)
            for path, contents in case['input_files'].items():
                assert isinstance(path, str) and path
                assert not Path(path).is_absolute() and '..' not in Path(path).parts
                assert isinstance(contents, str)
        if name == 'numeric-preservation':
            assert case['columns'] and case['rows']
            assert all(isinstance(column, str) for column in case['columns'])
            for row in case['rows']:
                assert len(row) == len(case['columns'])
                assert all(isinstance(value, str) and Decimal(value).is_finite() for value in row)
