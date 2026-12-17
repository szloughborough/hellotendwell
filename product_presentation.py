"""Presentation of existing product evidence; never infer missing specifications."""
import html

SUMMARIES = {
 'roborock-saros-10r': 'The Roborock Saros 10R is a robot vacuum and mop for buyers comparing furniture clearance, rug handling and dock upkeep. This profile separates the manufacturer’s listed features from the checks your home still needs. Use the specifications below to assess room access and connectivity, then confirm the selected US model and package before ordering.',
 'dreame-x50-ultra': 'The Dreame X50 Ultra is a robot vacuum and mop to consider when low furniture and mixed floor surfaces complicate your cleaning routine. This profile focuses on its stated operating configurations, carpet-handling choices and the difference between package versions. Compare those details with your rooms, network and maintenance plans before opening the exact US offer.'
}

# Literal excerpts of previously published facts, not newly inferred specifications.
EXCERPTS = {
 'roborock-saros-10r': ['3.14-inch body height','dual spinning mops','automatic mop detachment','StarSight Autonomous System 2.0.','2.4 GHz Wi-Fi; 5 GHz is not supported.'],
 'dreame-x50-ultra': ['VersaLift lowering the robot to 3.5 inches','2.4 GHz Wi-Fi.','removing mops','avoiding carpet','boosting suction.']
}

def source_facts(product):
 """Only verbatim existing fact/source pairs, preserving attribution and units."""
 return [(fact, evidence['official_url']) for evidence in product.get('evidence', [])
         if evidence.get('official_url') for fact in evidence.get('facts', [])]

def fact_list(product, limit=3):
 facts=source_facts(product)
 if not facts:return '<p class="evidence-gap">Specifications still to confirm. Read the listing checks before choosing.</p>'
 selected=[]
 for excerpt in EXCERPTS.get(product['slug'],[]):
  matches=[(quote,url) for quote,url in facts if excerpt in quote]
  if len(matches)!=1:raise ValueError('Ambiguous or unsupported fact excerpt: '+excerpt)
  selected.append((excerpt,matches[0][1],matches[0][0]))
 if not selected:selected=[(fact,url,fact) for fact,url in facts]
 return '<div class="listed-facts"><p>Manufacturer-listed details</p><ul>'+''.join(
  '<li data-fact-source="'+html.escape(url,quote=True)+'" data-fact-quote="'+html.escape(quote,quote=True)+'">'+html.escape(fact)+'</li>' for fact,url,quote in selected[:limit]
 )+'</ul></div>'

def hero_summary(product, fallback):
 return SUMMARIES.get(product['slug'],fallback)
