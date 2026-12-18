"""Negative checks for current production promotion, not relaxed content assertions."""
import copy,json,unittest
from pathlib import Path
import promote_review as p
class Promotion(unittest.TestCase):
 def setUp(self):
  self.config=p.read(p.ROOT/'release-promotion.json');self.library=p.read(p.ROOT/'data/verified-product-facts.json')
  self.report=p.read(p.ROOT/'reports/evidence/2026-12-18/model-media-pass/qa.json')
 def test_only_exact_two_known_gaps_are_accepted(self):
  p.validate_gap_report(self.report,self.config,self.library)
  changed=copy.deepcopy(self.report);changed['checks'].append({'rule':'AFFILIATE-INTEGRITY','status':'failed','detail':[]})
  with self.assertRaises(AssertionError):p.validate_gap_report(changed,self.config,self.library)
  changed=copy.deepcopy(self.report)
  next(c for c in changed['checks'] if c['rule']=='PRODUCT-SUMMARIES')['detail']['isolated'].append({'asin':'unapproved','words':0})
  with self.assertRaises(AssertionError):p.validate_gap_report(changed,self.config,self.library)
 def test_browser_failure_is_not_waived_as_staleness(self):
  changed=copy.deepcopy(self.report);c=next(c for c in changed['checks'] if c['rule']=='CURRENT-BROWSER-RENDER');c.update(status='failed',detail={'errors':[{'overflow':True}],'missing':[],'states':348,'expected':348})
  with self.assertRaises(AssertionError):p.validate_gap_report(changed,self.config,self.library)
 def test_promotion_keeps_404_noindex_and_removes_only_local_notice(self):
  release=p.read(p.ROOT/'release.json')
  source='<html><head><meta name="robots" content="noindex,nofollow"></head><body>'+p.NOTICE+'<h1>Model details</h1></body></html>'
  self.assertIn('content="index,follow"',p.transform(source,'index.html',release))
  self.assertIn('content="noindex,nofollow"',p.transform(source,'404.html',release))
  with self.assertRaises(AssertionError):p.transform(source.replace(p.NOTICE,''),'index.html',release)
 def test_actual_release_has_exact_protected_routes_and_no_unsafe_assets(self):
  target=p.TARGET
  self.assertEqual({x.relative_to(target).as_posix() for x in target.rglob('*.html')},{x.relative_to(p.SOURCE).as_posix() for x in p.SOURCE.rglob('*.html')})
  self.assertEqual((target/'assets/analytics.js').read_bytes(),(p.ROOT/'src/analytics.js').read_bytes())
  for path in target.rglob('*.html'):
   rel=path.relative_to(target).as_posix();expected=p.transform((p.SOURCE/rel).read_text(encoding='utf8'),rel,p.read(p.ROOT/'release.json'))
   self.assertEqual(path.read_text(encoding='utf8'),expected,rel)
  self.assertFalse(list(target.rglob('*.jpg')))
  self.assertFalse(list(target.rglob('*.eml')))
if __name__=='__main__':unittest.main()
