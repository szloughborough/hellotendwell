"""Negative regressions for the full rewrite, heading plan, FAQ and schema safeguards."""
import copy
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import final_site_audit as qa
from quality_audit import Document


class FinalSiteGuards(unittest.TestCase):
 def test_primary_keyword_cannot_disappear_from_h1_even_when_plan_agrees(self):
  plan={'h1':'Choose your option','primary_keyword':'robot vacuum buying guide','page_type':'article','h2':{}}
  errors=qa.heading_issues('/example/',plan,Document('<h1>Choose your option</h1>').root)
  self.assertTrue(any('primary intent' in e for e in errors))

 def test_generic_heading_cannot_be_accepted_by_changing_plan(self):
  plan={'h1':'Robot vacuum buying guide','primary_keyword':'robot vacuum buying guide','page_type':'article','h2':{'q':'Features'}}
  errors=qa.heading_issues('/example/',plan,Document('<h1>Robot vacuum buying guide</h1><h2 data-heading-key="q">Features</h2>').root)
  self.assertTrue(any('Generic H2' in e for e in errors))

 def test_schema_copy_allowlist_does_not_hide_entity_changes(self):
  original={'@type':'Article','@id':'/article#schema','headline':'Old','citation':['old'],'publisher':{'@id':'/#organization'}}
  revised={**original,'headline':'New','citation':['new']}
  self.assertEqual(qa.strip_article_copy(original),qa.strip_article_copy(revised))
  revised['publisher']={'@id':'/wrong-organization'}
  self.assertNotEqual(qa.strip_article_copy(original),qa.strip_article_copy(revised))

 def test_rendered_faq_and_paragraph_removal_are_detected(self):
  root=qa.ROOT
  with tempfile.TemporaryDirectory(prefix='tendwell-final-qa-') as directory:
   target=Path(directory)
   for folder in ['data','src','scripts','research','dist','dist-research-preview']:
    shutil.copytree(root/folder,target/folder,ignore=shutil.ignore_patterns('__pycache__','raw'))
   for name in ['build.py','interactive.py','product_presentation.py','reviewed_presentation.py','media_policy.py','editorial_briefs.py','editorial_render.py','seo_enrich.py','release_build.py','quality.config.json','release.json','package.json']:
    shutil.copy2(root/name,target/name)
   with patch.object(qa,'ROOT',target),patch.object(qa,'TARGET',target/'dist-research-preview'):
    baseline=qa.audit()
    rules={c['rule']:c['status'] for c in baseline['checks']}
    self.assertEqual(rules['DIRECTORY-FAQ'],'passed')
    self.assertEqual(rules['FULL-ARTICLE-REWRITE'],'passed')
    p=qa.TARGET/'products/index.html';text=p.read_text(encoding='utf8')
    p.write_text(re.sub(r'<section id="faq" class="wrap section prose directory-faq".*?</section>','',text,flags=re.S),encoding='utf8')
    a=json.loads((target/'data/editorial-articles.json').read_text(encoding='utf8'))['articles'][0]
    p=qa.TARGET/a['url'].strip('/')/'index.html';text=p.read_text(encoding='utf8')
    from html import escape
    p.write_text(text.replace(escape(a['sections'][0]['paragraphs'][0]),'',1),encoding='utf8')
    broken={c['rule']:c['status'] for c in qa.audit()['checks']}
    self.assertEqual(broken['DIRECTORY-FAQ'],'failed')
    self.assertEqual(broken['FULL-ARTICLE-REWRITE'],'failed')

 def test_faq_research_requires_sources_and_neutral_intent(self):
  from quality_audit import prohibited_faq
  research=json.loads((qa.ROOT/'research/directory-faq.json').read_text(encoding='utf8'))
  self.assertEqual(len(research['questions']),6)
  for q in research['questions']:
   self.assertTrue(q['sources']);self.assertFalse(prohibited_faq(q['question']))
   self.assertTrue(40<=len(q['answer'].split())<=100)
  self.assertIsNone(research['ahrefs']['volume'])

 def test_media_permission_and_model_quality_are_all_required(self):
  from media_policy import allowed
  asset={'review_status':'approved','source_url':'https://example.com/photo','license_basis':'documented campaign grant','permission_evidence':'grant-record','model_status':'verified','quality_status':'approved'}
  self.assertTrue(allowed(asset))
  for key in asset:
   bad={**asset,key:None};self.assertFalse(allowed(bad),key)
  self.assertFalse(allowed({**asset,'quality_status':'rejected_placeholder'}))
  self.assertFalse(allowed({**asset,'quality_status':'rejected_low_resolution'}))

 def test_media_blocking_does_not_hide_unrelated_schema_edits(self):
  from media_policy import sanitize_schema
  image='https://hellotendwell.com/assets/products/B0DHCJ571Z.jpg'
  node={'@type':'Product','image':image,'name':'Exact model','brand':{'name':'Brand'}}
  self.assertNotIn('image',sanitize_schema(node))
  changed={**node,'brand':{'name':'Wrong'}}
  self.assertNotEqual(sanitize_schema(node),sanitize_schema(changed))

 def test_uncleared_assets_absent_but_originals_preserved(self):
  from media_policy import blocked_paths
  for path in blocked_paths():
   self.assertTrue((qa.ROOT/'public/products'/Path(path).name).is_file())
   self.assertFalse((qa.TARGET/path.lstrip('/')).exists())
  for path in qa.TARGET.rglob('*.html'):
   text=path.read_text(encoding='utf8')
   self.assertFalse(any(p in text for p in blocked_paths()),str(path))
  catalog=json.loads((qa.TARGET/'assets/products.json').read_text(encoding='utf8'))
  self.assertEqual(len(catalog),50)
  self.assertFalse(any(p['image'] for p in catalog))


if __name__=='__main__':unittest.main()
