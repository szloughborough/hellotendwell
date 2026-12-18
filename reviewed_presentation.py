"""Opt-in presentation used exclusively by the separate research-preview builder."""
import copy
from html import escape

def public_fact_text(fact):
 text=fact['statement']
 if fact.get('conditions'):text+=' — '+fact['conditions']
 return text


def present_product(original,record):
 product=copy.deepcopy(original)
 accepted=record['facts']
 if any(f['review_status']!='accepted_for_local' or not f['local_presentation_allowed'] for f in accepted):
  raise ValueError('Unaccepted field in local presentation input')
 product['_reviewed_facts']=accepted
 product['_reviewed_market']=record['market']
 product['_reviewed_source_kind']=record['source_kind']
 # Keep the original catalog record intact on disk; avoid reprinting unreviewed numeric claims.
 product['catalog_title']='Recorded model identity: '+original['name']+'. Check the exact regional configuration and seller package.'
 if original.get('decision_rows'):
  product['decision_rows']=[
   ['Furniture access','Measure the complete route','Check the exact operating configuration, not only the body dimension.'],
   ['Dock servicing','Allow access for routine care','Check the manual before enclosing the station.'],
   ['Selected package','Separate model features from accessories','Confirm included parts and seller terms before ordering.']]
 product['evidence']=[]
 if accepted:
  product['evidence']=[{'model':product['name']+' ('+record['market']+')',
    'official_url':record['source_url'],'source_kind':record['source_kind'],
    'facts':[public_fact_text(f) for f in accepted],
    'limits':[('Archived manufacturer manual hosted by a third party. ' if record['source_kind']=='archived_manufacturer_manual' else 'Model-level manufacturer description. ')+'Confirm the exact regional configuration, seller package and operating instructions.']}]
 return product


def fact_list(product,limit=3):
 facts=product['_reviewed_facts'][:limit]
 if not facts:return '<p class="evidence-gap">Exact-model specifications still need confirmation. Check the selected configuration before choosing.</p>'
 label=('Archived manual details · ' if product.get('_reviewed_source_kind')=='archived_manufacturer_manual' else 'Manufacturer-listed details · ')+product['_reviewed_market']
 return '<div class="listed-facts"><p>'+escape(label)+'</p><ul>'+''.join(
  '<li data-fact-id="'+escape(f['id'],quote=True)+'" data-fact-source="'+escape(f['source_url'],quote=True)+'" data-fact-quote="'+escape(f['source_quote'],quote=True)+'">'+escape(public_fact_text(f))+'</li>' for f in facts
 )+'</ul></div>'
