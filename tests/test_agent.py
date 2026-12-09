import unittest
from agent import validate, pack_notes, fingerprint, page_id, demo_notes

class AgentTests(unittest.TestCase):
    def suggestion(self):
        return {"kind":"priority","title":"Request key","reason":"Blocked","action":"Contact owner","sources":["demo-1"]}
    def test_valid(self):
        s=self.suggestion()
        self.assertEqual(validate({"suggestions":[s]},{"demo-1"},[]),[s])
    def test_unknown_source(self):
        with self.assertRaises(ValueError):
            validate({"suggestions":[self.suggestion()]},{"other"},[])
    def test_duplicate(self):
        s=self.suggestion()
        self.assertEqual(validate({"suggestions":[s,s]},{"demo-1"},[]),[s])
    def test_history(self):
        self.assertEqual(validate({"suggestions":[self.suggestion()]},{"demo-1"},[{"title":"Request key"}]),[])
    def test_empty(self):
        self.assertEqual(validate({"suggestions":[]},set(),[]),[])
    def test_invalid_kind(self):
        s=self.suggestion();s["kind"]="execute"
        with self.assertRaises(ValueError): validate({"suggestions":[s]},{"demo-1"},[])
    def test_context(self):
        p=pack_notes(demo_notes(),[])
        self.assertEqual(len(p["notes"]),2)
    def test_context_cap(self):
        self.assertEqual(pack_notes([{"id":"x","text":"a"*1000}],[],100)["notes"],[])
    def test_page_id(self):
        self.assertEqual(page_id("12345678123456781234567812345678"),"12345678-1234-5678-1234-567812345678")
