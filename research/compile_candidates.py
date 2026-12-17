"""Compile internal research candidates; never modifies published product facts."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'research'


def normalized(text):
    text = unicodedata.normalize('NFKC', text).casefold()
    return re.sub(r'[^\w°]+', '', text)


def compile_candidates():
    plan = json.loads((HERE / 'claim-plan.json').read_text(encoding='utf8'))
    products = json.loads((ROOT / 'data/products.json').read_text(encoding='utf8'))
    lookup = {p['asin']: p for p in products}
    ids = [m['asin'] for m in plan['models']]
    if len(ids) != len(set(ids)) or set(ids) != set(lookup):
        raise ValueError('Research must cover each existing product exactly once')
    records = []
    for model in plan['models']:
        raw_path = HERE / 'raw' / (model['source'] + '.json')
        raw_bytes = raw_path.read_bytes()
        raw = json.loads(raw_bytes)
        source_text = raw.get('markdown') or ''
        facts = []
        for claim, needle in model['facts']:
            matched = bool(normalized(needle)) and normalized(needle) in normalized(source_text)
            facts.append({
                'candidate_statement': claim,
                'source_search_excerpt': needle,
                'excerpt_match': 'normalized_text_match' if matched else 'not_found',
                'review_status': 'needs_review',
                'publishable': False,
            })
        product = lookup[model['asin']]
        records.append({
            'asin': product['asin'], 'name': product['name'],
            'existing_url': '/products/' + product['slug'] + '/',
            'source_url': raw['url'], 'source_title': raw.get('title'),
            'http_status': raw.get('status'), 'retrieved_at': raw.get('retrieved_at'),
            'source_sha256': hashlib.sha256(raw_bytes).hexdigest(),
            'source_key': model['source'], 'region': model['region'],
            'source_kind': model.get('source_kind', 'manufacturer_page'),
            'identity_status': 'model_source_candidate_asin_configuration_not_confirmed',
            'availability': 'unknown', 'review_status': 'needs_review',
            'scope_notes': model.get('issues', []), 'facts': facts,
        })
    return {'status': 'internal_candidates_not_approved',
            'retrieved_at': plan['retrieved_at'],
            'warning': 'Text matching checks transcription only. It does not establish model scope, truth, conditions, ASIN identity, availability, or approval.',
            'products': records}


def main():
    result = compile_candidates()
    (HERE / 'product-candidates.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    rows = ['# Existing-model source research — review required', '',
            'Retrieved 2026-12-17. Covers the existing 50 products; no new products or URLs are proposed.', '',
            'All entries remain `needs_review`. A matching source excerpt is a transcription check, not a verified product fact. ASIN/package identity and current stock are not established. These candidates are excluded from the site build and structured data.', '',
            '| Existing product | Source / region | Excerpts matched | Scope and unresolved issues |',
            '|---|---|---|---|']
    missing = []
    for p in result['products']:
        count = sum(f['excerpt_match'] == 'normalized_text_match' for f in p['facts'])
        notes = '; '.join(p['scope_notes']) or 'Exact ASIN configuration and source context require review.'
        rows.append(f"| {p['name']} (`{p['asin']}`) | [Source]({p['source_url']}) · {p['region']} | {count}/{len(p['facts'])} | {notes.replace('|', '/')} |")
        for f in p['facts']:
            if f['excerpt_match'] == 'not_found':
                missing.append({'asin': p['asin'], 'source': p['source_key'], 'needle': f['source_search_excerpt']})
    rows.extend(['', '## Release boundary', '',
                 'Do not promote these candidates until missing excerpts, variant attribution and material conflicts are resolved. Manufacturer ratings are not independent testing. Manufacturer-store availability does not establish Amazon availability. No new prices, image rights, customer-review conclusions, search volumes or performance ratings were inferred.', '',
                 'Internal raw captures are ignored by Git. Candidate records preserve their hashes and retrieval dates; short search excerpts are retained for review. The original products, articles, route mapping, release settings, affiliate links and production deployment remain unchanged.', ''])
    (ROOT / 'reports/product-research-continuation.md').write_text('\n'.join(rows), encoding='utf8')
    (HERE / 'unmatched-excerpts.json').write_text(json.dumps(missing, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({'products': len(result['products']), 'candidates': sum(len(p['facts']) for p in result['products']), 'unmatched': len(missing), 'all_publishable': False}))


if __name__ == '__main__':
    main()
