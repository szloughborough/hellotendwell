"""Scene-led reading choices; all targets are existing articles, never product claims."""
from html import escape as E

# (page ID, short visible task, scene index in the four-column/three-row sheet)
CHOICES={
 'robots':[('p03','Pets & shedding',0),('p04','Carpets & rugs',1),('p10','Furniture clearance',2)],
 'floors':[('p37','Everyday hard floors',2),('p40','Carpets & deep cleaning',1),('p41','Pet messes',0)],
 'laundry':[('p33','Apartment-sized space',8),('p34','One machine or two?',9),('p35','Drying & ventilation',8)],
 'lawns':[('p15','Small & narrow yards',3),('p16','Hills & slopes',4),('p17','Wire-free boundaries',5)],
 'pools':[('p25','Leaves on the surface',6),('p23','Inground pools',7),('p24','Above-ground pools',7)],
 'windows':[('p44','Start with your windows',11),('p45','WINBOT W3 setup',11),('p46','WINBOT W2S upkeep',11)],
 'dishes':[('p48','Countertop space',10),('p47','Portable options',10),('p50','Built-in installation',10)]}

ARROW='<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 12h16m-6-6 6 6-6 6"/></svg>'

def header(key,category,heading,guide_count,model_count,scene_index):
 return ('<section class="wrap category-visual-hero"><div>'+heading('',category[1],category[2]).replace('class="page-head wrap"','class="page-head"')+
  f'<nav class="category-section-links" aria-label="On this {E(category[0])} page"><a href="#category-guides">{guide_count} guides {ARROW}</a><a href="#category-models">{model_count} model profiles {ARROW}</a><a href="#category-checks">Fit checks {ARROW}</a></nav></div>'+
  f'<figure class="category-scene-cover"><span class="scene-photo scene-{scene_index}" role="img" aria-label="Illustrative {E(category[0].lower())} household scene"></span><figcaption>AI-generated household scene · not a product photo</figcaption></figure></section>')

def choices(key,articles):
 links=[]
 for pid,label,scene in CHOICES[key]:
  a=articles[pid]
  links.append(f'<a class="category-task" href="{E(a["url"])}"><span class="category-task-photo" style="--task-x:{scene%4};--task-y:{scene//4}" aria-hidden="true"></span><span class="category-task-label"><strong>{E(label)}</strong>{ARROW}</span><span class="category-task-guide">{E(a["title"])}</span><span class="category-task-action">Read the guide {ARROW}</span></a>')
 return '<nav class="wrap category-task-nav" aria-label="Choose a reading task"><p class="category-choice-title">What brings you here?</p><div class="category-task-grid">'+''.join(links)+'</div><p class="scene-disclosure">AI-generated scenes illustrate the household task, not a specific model.</p></nav>'

def checks(category):
 icons=['<path d="M4 6h16v12H4zM8 6v4m4-4v3m4-3v4"/>','<path d="M4 20V8l8-5 8 5v12M8 20v-7h8v7"/>','<path d="M5 6h14v15H5zM9 6V3h6v3M8 11h8M8 15h8"/>']
 return '<section class="wrap category-visual-checks" id="category-checks"><div class="section-head"><h2>Three checks worth making.</h2><a class="text-link" href="/compare/">Compare your choices</a></div><ol>'+''.join('<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">'+icons[i]+'</svg><span>'+E(text)+'</span></li>' for i,text in enumerate(category[4]))+'</ol></section>'
