import unittest
from triage import classify

class TriageTests(unittest.TestCase):
    def test_benign(self):
        self.assertEqual(classify('/search?q=hello'), [])
    def test_encoded_xss(self):
        self.assertEqual(classify('/?q=%3Cscript%3E'), ['xss_candidate'])
    def test_template(self):
        self.assertEqual(classify('/?q=%7B%7B7*7%7D%7D'), ['template_candidate'])
    def test_crlf(self):
        self.assertEqual(classify('/?q=a%0D%0Ab'), ['crlf_candidate'])
    def test_multiple(self):
        self.assertEqual(classify('/?q=%3Cscript%3E%0A'), ['xss_candidate', 'crlf_candidate'])
    def test_documentation_false_positive(self):
        self.assertEqual(classify('/docs?q=%3Cscript%3E'), ['xss_candidate'])

if __name__ == '__main__':
    unittest.main()
