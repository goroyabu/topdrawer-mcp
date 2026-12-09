from pathlib import Path
import shutil
import pytest

pytestmark = pytest.mark.unit
ROOT = Path(__file__).resolve().parents[2]


def test_distributed_skill_works_as_copied_bundle(tmp_path):
    from tests.support.skill_bundle import validate_skill_bundle
    target = tmp_path / 'topdrawer-plotting'
    shutil.copytree(ROOT / 'skills/topdrawer-plotting', target)
    assert validate_skill_bundle(target) == []


@pytest.mark.parametrize('content', [
    '# Missing metadata',
    '---\nname: [invalid\n---\n',
    '---\nname: wrong-name\ndescription: valid\n---\n',
    '---\nname: demo\ndescription: ""\n---\n',
    '---\nname: demo\ndescription: ' + 'x' * 1025 + '\n---\n',
    '---\nname: demo\ndescription: valid\n---\n[missing](references/missing.md)',
    '---\nname: demo\ndescription: valid\n---\n[outside](../outside.md)',
])
def test_invalid_bundles_are_rejected(tmp_path, content):
    from tests.support.skill_bundle import validate_skill_bundle
    skill = tmp_path / 'demo'
    skill.mkdir()
    (skill / 'SKILL.md').write_text(content)
    (tmp_path / 'outside.md').write_text('outside')
    assert validate_skill_bundle(skill)


def test_links_in_fences_and_external_links_are_not_local_requirements(tmp_path):
    from tests.support.skill_bundle import validate_skill_bundle
    skill = tmp_path / 'demo'
    skill.mkdir()
    (skill / 'SKILL.md').write_text('---\nname: demo\ndescription: valid\n---\n[web](https://example.com) [heading](#here)\n```md\n[example](missing.md)\n```\n')
    assert validate_skill_bundle(skill) == []


def test_reference_links_are_relative_to_the_document(tmp_path):
    from tests.support.skill_bundle import validate_skill_bundle
    skill = tmp_path / 'demo'
    (skill / 'references').mkdir(parents=True)
    (skill / 'assets').mkdir()
    (skill / 'assets/data.txt').write_text('data')
    (skill / 'SKILL.md').write_text('---\nname: demo\ndescription: valid\n---\n[guide](references/guide.md)')
    (skill / 'references/guide.md').write_text('[data](../assets/data.txt)')
    assert validate_skill_bundle(skill) == []
