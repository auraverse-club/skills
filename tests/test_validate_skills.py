import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import validate_skill


class SkillValidationTests(unittest.TestCase):
    def validate(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'example' / 'SKILL.md'
            path.parent.mkdir()
            path.write_text(text, encoding='utf-8')
            return validate_skill(path)

    def test_valid_multiline_and_reordered_frontmatter(self):
        self.assertEqual([], self.validate('---\ndescription: >\n  Useful description\nname: example\n---\n## Output\nResult\n## Example request\nPrompt\n'))

    def test_invalid_yaml(self):
        errors = self.validate('---\nname: example\ndescription: broken: yaml\n---\n## Output\nResult\n## Example request\nPrompt\n')
        self.assertTrue(any('invalid YAML' in error for error in errors))

    def test_empty_required_sections(self):
        errors = self.validate('---\nname: example\ndescription: Description\n---\n## Output\n\n## Example request\n')
        self.assertEqual(2, len(errors))

    def test_headings_inside_fenced_code_are_not_sections(self):
        errors = self.validate('---\nname: example\ndescription: Description\n---\n\n```md\n## Output\nExample\n## Example request\nPrompt\n```\n')
        self.assertEqual(2, len(errors))

    def test_wrong_name_and_non_string_description(self):
        errors = self.validate('---\nname: wrong\ndescription: 123\n---\n## Output\nResult\n## Example request\nPrompt\n')
        self.assertEqual(2, len(errors))


if __name__ == '__main__':
    unittest.main()
