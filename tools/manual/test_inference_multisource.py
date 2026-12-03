"""Authored inference citations only; no repository manual or ledger read."""
import csv
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
source=HERE/'inference_ledger.py'
spec=importlib.util.spec_from_file_location('authored_inference',source)
il=importlib.util.module_from_spec(spec);spec.loader.exec_module(il)
class GroupedCitationTests(unittest.TestCase):
 def render(self,source):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);manual=root/'manual';manual.mkdir()
   (manual/'chapter.md').write_text('| "Authored key" | A "quoted" claim | '+source+' |\n',encoding='utf-8')
   with patch.object(il,'ROOT',root),patch.object(il,'MANUAL',manual):
    return list(csv.reader(io.StringIO(il.render()),delimiter='\t'))
 def check(self,source,cited):
  self.assertEqual(self.render(source),[['file','row','cited','text'],['manual/chapter.md','"Authored key"',cited,'A "quoted" claim']])
 def test_grouped_sources(self):self.check('[inf] (notes/a.md; notes/b.md)','notes/a.md, notes/b.md')
 def test_order_fragments_and_dedup(self):self.check('[inf] (`notes/b.md#topic`; notes/a.md; notes/b.md#topic); [inf] (notes/a.md)','notes/b.md#topic, notes/a.md')
 def test_single_and_separate(self):
  self.check('[inf] (notes/a.md#topic)','notes/a.md#topic')
  self.check('[inf] (notes/a.md); [inf] (notes/b.md)','notes/a.md, notes/b.md')
 def test_no_citation_or_nonpath_parenthesis(self):
  self.check('[inf] no cited notes','')
  self.check('[inf] (authored explanatory prose)','')
 def test_previous_bare_parenthesis_is_retained(self):self.check('[inf] explanation (notes/a.md)','notes/a.md')
 def test_stronger_evidence_is_still_excluded(self):self.assertEqual(self.render('[inf][doc] (notes/a.md; notes/b.md)'),[['file','row','cited','text']])
if __name__=='__main__':unittest.main()
