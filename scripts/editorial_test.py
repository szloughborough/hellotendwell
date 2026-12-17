"""Guard the reading routes and evidence boundary of this article update."""
import json
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from editorial_briefs import BRIEFS,reading_brief
from quality_audit import fingerprints


class EditorialRoutes(unittest.TestCase):
 def setUp(self):
  self.articles=json.loads((ROOT/'data/articles.json').read_text(encoding='utf8'))
  self.by_id={a['page_id']:a for a in self.articles}

 def test_scope_and_destinations(self):
  approved={p['canonical'][0].replace('https://hellotendwell.com','') for p in json.loads((ROOT/'data/page-contract.json').read_text(encoding='utf8'))['pages'] if p['canonical']}
  for page_id,brief in BRIEFS.items():
   self.assertIn(brief['next'][0],approved)
   self.assertEqual(len(brief['basis']),len(brief['steps']))
   self.assertIsNotNone(reading_brief(self.by_id[page_id]))
  self.assertIsNone(reading_brief(self.by_id['p02']))

 def test_missing_anchor_is_rejected(self):
  changed={**self.by_id['p10'],'sections':[]}
  with self.assertRaises(ValueError):reading_brief(changed)

 def test_all_original_article_text_and_sources_retained(self):
  for page_id in BRIEFS:
   article=self.by_id[page_id]
   text=(ROOT/'dist'/article['url'].strip('/')/'index.html').read_text(encoding='utf8')
   from html import unescape
   text=unescape(text)
   for section in article['sections']:
    for paragraph in section.get('paragraphs',[]):self.assertIn(paragraph,text)
   self.assertIn('data-heading-key="reading-brief"',text)
   for source in article.get('sources',[]):self.assertIn(source['url'],text)

 def test_candidate_library_does_not_feed_reading_component(self):
  source=(ROOT/'editorial_briefs.py').read_text(encoding='utf8')
  self.assertNotIn('product-candidates',source)
  self.assertNotIn('claim-plan',source)

 def test_fingerprint_covers_reading_component(self):
  import tempfile,shutil
  with tempfile.TemporaryDirectory(prefix='tendwell-fingerprint-') as directory:
   r=Path(directory)
   for d in ['data','src','dist','scripts']:shutil.copytree(ROOT/d,r/d,ignore=shutil.ignore_patterns('__pycache__'))
   for name in ['build.py','interactive.py','product_presentation.py','editorial_briefs.py','seo_enrich.py','release_build.py','release.json','quality.config.json','template-version.json','package.json']:shutil.copy2(ROOT/name,r/name)
   before=fingerprints(r)
   with (r/'editorial_briefs.py').open('a',encoding='utf8') as f:f.write('\n# Changed reading content\n')
   after=fingerprints(r)
   self.assertNotEqual(before['input_sha256'],after['input_sha256'])
   self.assertEqual(before['artifact_sha256'],after['artifact_sha256'])


if __name__=='__main__':unittest.main()
