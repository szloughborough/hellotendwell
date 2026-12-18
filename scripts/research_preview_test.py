"""Validate local-only reviewed facts and protected release separation."""
import csv
import json
import re
import sys
import unittest
from pathlib import Path
from html import unescape
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from reviewed_presentation import public_fact_text,present_product
from media_policy import sanitize_head
from quality_audit import Document


class ResearchPreview(unittest.TestCase):
 def setUp(self):
  self.target=ROOT/'dist-research-preview'
  self.library=json.loads((ROOT/'data/verified-product-facts.json').read_text(encoding='utf8'))
  self.accepted={f['id']:f for p in self.library['products'].values() for f in p['facts']}

 def test_quarantine_and_identity_scope(self):
  self.assertEqual(len(self.library['products']),50)
  self.assertEqual(len(self.accepted),144)
  self.assertEqual({k for k,p in self.library['products'].items() if not p['facts']},{'B0HF51H3FS','B0F83L872B'})
  for field in self.accepted.values():
   self.assertFalse(field['publishable'])
   self.assertTrue(field['local_presentation_allowed'])
   self.assertEqual(field['reviewed_by'],'Codex')

 def test_changed_source_decision_cannot_inherit_review(self):
  import hashlib,tempfile
  sys.path.insert(0,str(ROOT/'research'))
  from compile_verified_facts import verify_review_session
  with tempfile.TemporaryDirectory(prefix='tendwell-review-boundary-') as directory:
   base=Path(directory)
   (base/'decision.json').write_text('original',encoding='utf8')
   digest=hashlib.sha256((base/'decision.json').read_bytes()).hexdigest()
   (base/'field-review-session.json').write_text(json.dumps({'reviewed_inputs':{'decision.json':digest}}),encoding='utf8')
   verify_review_session(base)
   (base/'decision.json').write_text('changed',encoding='utf8')
   with self.assertRaises(AssertionError):verify_review_session(base)

 def test_noindex_metadata_and_affiliate_contract(self):
  originals={p.relative_to(ROOT/'dist').as_posix():p for p in (ROOT/'dist').rglob('*.html')}
  previews={p.relative_to(self.target).as_posix():p for p in self.target.rglob('*.html')}
  self.assertEqual(set(originals),set(previews))
  for name,path in previews.items():
   before=Document(originals[name].read_text(encoding='utf8')).root
   after=Document(path.read_text(encoding='utf8')).root
   self.assertEqual(len(after.find('h1')),1)
   robots=[n.attrs['content'] for n in after.find('meta') if n.attrs.get('name')=='robots']
   self.assertEqual(robots,['noindex,nofollow'])
   signature=lambda doc:sorted(json.dumps(n.attrs,sort_keys=True) for n in doc.find('a') if 'sponsored' in n.attrs.get('rel','').split())
   self.assertEqual(signature(before),signature(after),name)
   # Heads differ only in robots; JSON-LD and affiliate tracking attributes remain original.
   h1=sanitize_head(re.search(r'<head>.*?</head>',originals[name].read_text(encoding='utf8'),re.S).group().replace('content="index,follow"','content="noindex,nofollow"'))
   h2=re.search(r'<head>.*?</head>',path.read_text(encoding='utf8'),re.S).group()
   strip_schema=lambda s:re.sub(r'<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
   self.assertEqual(strip_schema(h1),strip_schema(h2),name)
   original_schema=[json.loads(s) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h1,re.S)]
   actual_schema=[json.loads(s) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h2,re.S)]
   def remove_article_copy(node):
    if isinstance(node,dict):
     return {key:remove_article_copy(value) for key,value in node.items() if not (node.get('@type')=='Article' and key in ['headline','citation'])}
    if isinstance(node,list):return [remove_article_copy(value) for value in node]
    return node
   self.assertEqual(remove_article_copy(original_schema),remove_article_copy(actual_schema),name)
  self.assertNotIn('<loc>',(self.target/'sitemap.xml').read_text())
  self.assertIn('Disallow: /',(self.target/'robots.txt').read_text())
  self.assertNotIn('G-952F72ZS1J',(self.target/'assets/analytics.js').read_text())

 def test_every_rendered_fact_matches_reviewed_statement_source_and_quote(self):
  for path in self.target.rglob('*.html'):
   doc=Document(path.read_text(encoding='utf8')).root
   for node in doc.find('li'):
    fid=node.attrs.get('data-fact-id')
    if not fid:continue
    self.assertIn(fid,self.accepted)
    f=self.accepted[fid]
    self.assertEqual(node.text(),public_fact_text(f))
    self.assertEqual(node.attrs['data-fact-source'],f['source_url'])
    self.assertEqual(node.attrs['data-fact-quote'],f['source_quote'])

 def test_pending_profiles_do_not_fall_back_to_legacy_facts(self):
  products=json.loads((ROOT/'data/products.json').read_text(encoding='utf8'))
  for p in products:
   record=self.library['products'][p['asin']]
   if not record['facts']:
    presented=present_product(p,record)
    self.assertEqual(presented['evidence'],[])
    doc=Document((self.target/'products'/p['slug']/'index.html').read_text(encoding='utf8')).root
    hero=next(n for n in doc.find('section') if n.attrs.get('id')=='product-hero')
    self.assertFalse([n for n in hero.find('li') if n.attrs.get('data-fact-id')])

 def test_summary_counts_and_no_legacy_us_claim_in_saros_profile(self):
  with (ROOT/'research/product-summaries.tsv').open(encoding='utf8',newline='') as f:rows=list(csv.DictReader(f,delimiter='\t'))
  self.assertEqual(len(rows),48)
  for row in rows:self.assertTrue(45<=len(row['summary'].split())<=65)
  text=unescape((self.target/'products/roborock-saros-10r/index.html').read_text(encoding='utf8'))
  self.assertNotIn('Roborock’s US information lists a 3.14-inch body and 2.4 GHz Wi-Fi support',text)
  self.assertNotIn('https://us.roborock.com/products/roborock-saros-10r',text)


if __name__=='__main__':unittest.main()
