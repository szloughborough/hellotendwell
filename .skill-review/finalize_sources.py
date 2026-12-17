from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=root/'build.py';s=p.read_text(encoding='utf8')
old='Budget ranges reflect catalog snapshots from October 24–26, 2026, not current prices. Check the retailer for the exact variant and final total.'
assert old in s
p.write_text(s.replace(old,'Budget ranges use dated catalog snapshots; each profile shows its recorded date. They are not current prices. Check the retailer for the exact variant and final total.'),encoding='utf8',newline='\n')
p=root/'.skill-review/browser-review.mjs';s=p.read_text(encoding='utf8');old="await p.focus('.single-product-image');checks.push"
assert old in s
(root/'.skill-review/browser-review-final.mjs').write_text(s.replace(old,"await p.focus('.single-product-image');await p.keyboard.press('Tab');await p.keyboard.press('Shift+Tab');checks.push"),encoding='utf8',newline='\n')
