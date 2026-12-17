"""Negative guards for the adapted quality contract; uses isolated temporary files."""
import copy,shutil,tempfile,unittest
from pathlib import Path
from quality_audit import ROOT,audit,current_evidence,exact_set,fingerprints,load,valid_fact,prohibited_faq,source_questions

class QualityGuards(unittest.TestCase):
 def test_same_count_wrong_sitemap_is_not_accepted(self):
  self.assertTrue(exact_set(['/approved/','/also-approved/'],['/approved/','/wrong/'])['missing'])
 def test_duplicate_sitemap_member(self):self.assertTrue(exact_set(['/a/'],['/a/','/a/'])['duplicates'])
 def test_faq_reputation_exclusions(self):
  self.assertTrue(prohibited_faq('Is this brand a scam?'));self.assertTrue(prohibited_faq('Is this brand legitimate?'));self.assertFalse(prohibited_faq('Does this model support 2.4 GHz Wi-Fi?'))
 def test_draft_source_questions_are_not_skipped(self):
  draft={'status':'draft','faq':[{'question':'Is this brand legitimate?','answer':'Placeholder draft'}]}
  self.assertTrue(any(prohibited_faq(q) for q in source_questions(draft)))
 def test_fact_text_and_source_both_required(self):
  product=load(ROOT/'data/products.json')[0];e=product['evidence'][0]
  self.assertTrue(valid_fact(product,e['facts'][0],e['official_url']))
  self.assertFalse(valid_fact(product,'Invented performance claim',e['official_url']))
  self.assertFalse(valid_fact(product,e['facts'][0],'https://example.invalid/another-model'))
 def test_stale_human_evidence_is_not_current(self):
  fp={'artifact_sha256':'original','input_sha256':'inputs','config_sha256':'config'}
  self.assertTrue(current_evidence(fp,fp));changed={**fp,'artifact_sha256':'changed'};self.assertFalse(current_evidence(fp,changed))
 def test_actual_rendered_fabrication_is_rejected(self):
  with tempfile.TemporaryDirectory(prefix='tendwell-quality-') as directory:
   r=Path(directory)
   for name in ['data','src','dist','scripts']:shutil.copytree(ROOT/name,r/name,ignore=shutil.ignore_patterns('__pycache__'))
   for name in ['build.py','interactive.py','product_presentation.py','editorial_briefs.py','seo_enrich.py','release_build.py','release.json','quality.config.json','template-version.json','package.json']:shutil.copy2(ROOT/name,r/name)
   original=audit(r);self.assertEqual(next(c['status'] for c in original['checks'] if c['rule']=='CARD-FACT-IDENTITY'),'passed')
   p=r/'dist/products/index.html';s=p.read_text(encoding='utf8');needle='data-fact-source="';start=s.index(needle);end=s.index('>',start)+1;s=s[:end]+'Invented performance claim. '+s[end:];p.write_text(s,encoding='utf8')
   report=audit(r);self.assertEqual(next(c['status'] for c in report['checks'] if c['rule']=='CARD-FACT-IDENTITY'),'failed')

if __name__=='__main__':unittest.main()
