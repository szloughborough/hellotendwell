"""Draft intents for existing routes. Does not alter metadata, content or build output."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'research'
DOMAIN = 'https://hellotendwell.com'
LABELS = {'robots': 'robot vacuum', 'floors': 'wet dry vacuum', 'pools': 'robotic pool cleaner', 'lawns': 'robot lawn mower', 'laundry': 'washer and dryer', 'windows': 'window cleaning robot', 'dishes': 'dishwasher'}
# Editorial intent decisions from category research; never infer target terms from an existing title.
ARTICLE_INTENTS = [
('robots','robot vacuum buying guide','Choose a robot vacuum for the whole home'),
('robots','robot vacuum and mop','Evaluate combined vacuuming and mopping'),
('robots','robot vacuum for pet hair','Plan for fur, brush cleaning and pet-related obstacles'),
('robots','robot vacuum for carpet','Evaluate rugs, pile and mop separation'),
('robots','robot vacuum for hardwood floors','Evaluate water control and floor-care compatibility'),
('robots','self emptying robot vacuum','Understand dock automation and remaining chores'),
('robots','robot vacuum obstacle avoidance','Understand obstacle claims and limitations'),
('robots','Roborock vs Dreame','Compare brand ranges using specific model evidence'),
('robots','Roborock vs ECOVACS','Compare model approaches rather than declare a brand winner'),
('robots','Roborock Saros 10R clearance','Plan furniture access and dock placement, not duplicate the product profile'),
('robots','Dreame X50 Ultra maintenance','Understand ownership tasks, not duplicate the product profile'),
('robots','robot vacuum not charging','Troubleshoot charging before replacing equipment'),
('lawns','robot lawn mower buying guide','Choose navigation and capacity for the actual yard'),
('lawns','robot lawn mower for 1 acre','Assess usable coverage and operating schedule'),
('lawns','robot lawn mower for small yards','Assess narrow spaces and installation burden'),
('lawns','robot lawn mower for hills','Interpret slopes and boundary limitations'),
('lawns','robot lawn mower without perimeter wire','Compare RTK, LiDAR and vision setup needs'),
('lawns','GOAT O1000 RTK garage compatibility','Separate mower specifications from garage bundle contents'),
('lawns','Dreame A3 AWD Pro capacity versions','Choose between explicitly identified capacity variants'),
('lawns','Mammotion LUBA 3 AWD buying guide','Evaluate this external model with separately sourced documentation'),
('pools','robotic pool cleaner buying guide','Choose coverage, filtration and retrieval for a pool'),
('pools','cordless robotic pool cleaner','Evaluate charging and retrieval tradeoffs'),
('pools','robotic pool cleaner for inground pools','Match pool finish, shape and cleaning coverage'),
('pools','robotic pool cleaner for above ground pools','Check liner and wall compatibility before selection'),
('pools','robotic pool skimmer','Distinguish floating debris removal from submerged cleaning'),
('pools','Beatbot vs Aiper','Compare models performing the same pool-cleaning task'),
('pools','Beatbot vs Dolphin','Compare cordless and corded ownership approaches'),
('pools','robotic pool cleaner vs suction cleaner','Compare installation and operating dependencies'),
('laundry','washer dryer combo buying guide','Choose a combined washer/dryer for household loads'),
('laundry','ventless washer dryer combo','Understand installation and drying requirements'),
('laundry','heat pump dryer','Understand technology and maintenance independently of combo machines'),
('laundry','compact washer and dryer','Plan a separate compact pair and stacking space'),
('laundry','washer dryer combo for apartment','Check tenancy, connections and installation constraints'),
('laundry','washer dryer combo vs separate','Compare throughput, space and household routines'),
('laundry','heat pump dryer vs vented dryer','Compare ventilation and ownership tradeoffs'),
('laundry','Midea washer dryer combo models','Distinguish the brand model range and installation requirements'),
('floors','vacuum mop combo','Choose a hard-floor washing format'),
('floors','cordless wet dry vacuum','Distinguish floor washers from utility wet/dry vacuums'),
('floors','steam vacuum cleaner','Clarify steam washing versus suction and extraction'),
('floors','carpet cleaner machine buying guide','Choose carpet extraction equipment, separate from floor washers'),
('floors','carpet cleaner for pets','Plan pet-stain extraction and after-use cleaning'),
('floors','Tineco vacuum mop models','Compare exact models from separate manufacturer research'),
('floors','wet dry vacuum vs steam mop','Choose a cleaning method for the floor-care instructions'),
('windows','window cleaning robot buying guide','Check glass layout, access and setup requirements'),
('windows','WINBOT W3 OMNI setup','Plan placement and pad care, separate from the model profile'),
('windows','WINBOT W2S station differences','Identify the exact station variant before comparing'),
('dishes','portable dishwasher','Compare movable formats and connection requirements'),
('dishes','countertop dishwasher','Choose tank or faucet installation on a counter'),
('dishes','drawer dishwasher','Assess drawer layout and cabinet installation'),
('dishes','built in dishwasher buying guide','Plan fixed cabinet fit and installation scope')
]


def main():
    articles = json.loads((ROOT / 'data/articles.json').read_text(encoding='utf8'))
    products = json.loads((ROOT / 'data/products.json').read_text(encoding='utf8'))
    seeds = json.loads((HERE / 'seo-seeds.json').read_text(encoding='utf8'))
    pages = json.loads((ROOT / 'data/page-contract.json').read_text(encoding='utf8'))['pages']
    plans = {}
    for index, (article, (cluster, keyword, task)) in enumerate(zip(articles, ARTICLE_INTENTS, strict=True), start=1):
        if article['page_id'] != f'p{index:02d}':
            raise ValueError('Article order changed; review the explicit intent mapping before regeneration')
        plans[article['url']] = dict(cluster=cluster, keyword=keyword, intent_question=task, page_type='article',
            proposed_h1=keyword[0].upper()+keyword[1:], h2={},
            content_action='Rewrite only after approved outline and source review; preserve URL and metadata',
            source=seeds['clusters'][cluster]['source'], outline_status='needs_individual_editorial_outline')
    for product in products:
        name = product['name']
        plans['/products/'+product['slug']+'/'] = dict(cluster=product['category'], keyword=name,
            intent_question='Assess exact model specifications, compatibility and alternatives', page_type='product', proposed_h1=name,
            h2={'fit': f'Is {name} suited to your home?', 'specifications': f'{name} specifications and conditions',
                'maintenance': f'Using and maintaining {name}', 'alternatives': f'Alternatives to {name}',
                'purchase': f'Check the {name} configuration before buying'},
            content_action='Use only approved non-conflicting facts; no inventory, rating or hands-on claims',
            source='research/product-candidates.json#'+product['asin'], outline_status='draft_module_proposal_not_complete_render_contract')
    for cluster, label in LABELS.items():
        plans['/categories/'+cluster+'/'] = dict(cluster=cluster, keyword=label+' guides',
            intent_question='Find relevant reading and model profiles within this category', page_type='category',
            proposed_h1=label[0].upper()+label[1:]+' guides', h2={'reading':label.capitalize()+' buying questions','profiles':label.capitalize()+' model profiles'},
            source=seeds['clusters'][cluster]['source'],content_action='Category hub; guide article owns the detailed selection question',outline_status='draft_module_proposal_not_complete_render_contract')
    specials = {
        '/': ('home-care equipment guides','Find a home-care topic and continue reading','home'),
        '/products/': ('home-care equipment directory','Find an exact model profile','directory'),
        '/guides/': ('home-care buying guides','Browse guides by task and topic','guides'),
        '/compare/': ('compare home-care equipment','Compare user-selected existing models','interactive_comparison'),
        '/method/': ('research approach','Understand the documentation-based editorial method','trust'),
        '/privacy/': ('privacy','Understand existing privacy terms','legal'),
        '/disclosure/': ('affiliate disclosure','Understand the existing affiliate relationship','legal')}
    for url,(keyword,task,kind) in specials.items():
        plans[url]=dict(cluster='site',keyword=keyword,intent_question=task,page_type=kind,proposed_h1=None,h2={},source='site-brief.yaml',content_action='Preserve legal intent and current tracking; commercial wording requires approval',outline_status='needs_individual_editorial_outline')
    expected={p['canonical'][0] for p in pages if p['canonical']}
    actual={DOMAIN+url for url in plans}
    if expected != actual: raise ValueError({'missing':sorted(expected-actual),'extra':sorted(actual-expected)})
    rows=[]
    for url,plan in sorted(plans.items()):
        rows.append(dict(keyword=plan['keyword'],cluster=plan['cluster'],intent_question=plan['intent_question'],page_type=plan['page_type'],url=DOMAIN+url,source=plan['source'],volume='',difficulty='',status='editorial_draft_requires_approval'))
    with (ROOT/'reports/keyword-url-map.csv').open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    result={'status':'draft_not_render_input','market':'US','research_method':seeds['method'],
            'metrics_available':False,'note':'Not a completed heading deployment contract. Existing H2 coverage and article outlines remain pending. Model names are entity terms, not measured search demand.', 'pages':plans}
    (HERE/'heading-plan-draft.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    (HERE/'sitemap-plan.txt').write_text('\n'.join(sorted(actual))+'\n',encoding='utf8')
    print(f'Draft intents: {len(rows)}; exact existing canonical URL set; no metadata or page changes')


if __name__=='__main__':main()
