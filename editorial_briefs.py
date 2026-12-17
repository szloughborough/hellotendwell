"""Reading guides derived from existing article advice, not new product specifications."""
from html import escape

BRIEFS = {
 'p01': {
  'heading':'Choose a robot vacuum in the right order',
  'answer':'Start with the route it must clean. Then choose the upkeep you can manage. Compare optional automation only after those two checks.',
  'steps':[
   ('Check access','List essential rooms, low furniture and transitions. A missed essential room is a reason to reconsider the shortlist.','section-0'),
   ('Plan the upkeep','Choose an accessible dock location and decide how you will handle tanks, bins and replacement supplies.','section-1'),
   ('Define success','Write down the routes and routine you expect it to handle before comparing upgrades.','section-5')],
  'next':('/blog/robot-vacuum-self-emptying/','Understand what a self-emptying dock still needs'),
  'basis':['p01:section-0','p01:section-1','p01:section-5']
 },
 'p10': {
  'heading':'Plan the Saros 10R route before the purchase',
  'answer':'Measure the complete path to the room you want cleaned, then check whether you can reach and service the dock. A body-height figure alone cannot answer both questions.',
  'steps':[
   ('Measure the route','Record the lowest opening along the whole path, including furniture trim, rugs and changes in floor height.','section-6'),
   ('Rehearse dock care','Check lid opening, tank removal and the walk to your water supply against the exact installation instructions.','section-7'),
   ('Name the improvement','Write down the task your current routine cannot handle. Use that task to judge whether a replacement would help.','section-9')],
  'next':('/products/roborock-saros-10r/','Read the Saros 10R model profile'),
  'basis':['p10:section-6','p10:section-7','p10:section-9']
 },
 'p11': {
  'heading':'Make an X50 Ultra upkeep checklist',
  'answer':'Read the exact model instructions and build a routine around the parts you will handle. Keep package extras separate from the cleaning tasks the robot and dock still leave you.',
  'steps':[
   ('Identify the package','Record the exact model and included accessories. Count only the extras you would otherwise need to buy.','section-5'),
   ('Check the cleaning sequence','Confirm the carpet-handling configuration and settings for your rooms rather than assuming every mode suits every surface.','section-6'),
   ('Compare the routine','List the manual interventions in your current routine and the specific obstruction an upgrade would need to resolve.','section-4')],
  'next':('/products/dreame-x50-ultra/','Read the X50 Ultra model profile'),
  'basis':['p11:section-5','p11:section-6','p11:section-4']
 }
}


def reading_brief(article):
 brief=BRIEFS.get(article['page_id'])
 if not brief:return None
 ids={f'section-{i}' for i in range(len(article['sections']))}
 if any(anchor not in ids for _,_,anchor in brief['steps']):
  raise ValueError('Editorial reading route points outside the source article')
 e=escape
 rows=''.join('<li><a href="#'+anchor+'">'+e(label)+'</a><p>'+e(detail)+'</p></li>' for label,detail,anchor in brief['steps'])
 url,label=brief['next']
 return ('<section class="reading-brief" aria-labelledby="reading-brief-title">'
         '<h2 id="reading-brief-title" data-heading-key="reading-brief">'+e(brief['heading'])+'</h2>'
         '<p class="reading-brief-answer">'+e(brief['answer'])+'</p>'
         '<ol class="reading-route">'+rows+'</ol>'
         '<p class="reading-brief-next"><a href="'+e(url,quote=True)+'">'+e(label)+'</a></p></section>')
