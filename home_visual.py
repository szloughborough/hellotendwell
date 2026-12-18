"""Illustrative home navigation; never a substitute for licensed product media."""
from html import escape

def opening():
 return '''<section class="wrap home-visual-hero"><div class="hero-copy"><h1>Find the right help for your home.</h1><p class="lead">Your home. Your next chore. Find a guide that fits.</p><div class="actions"><a class="button" href="#home-topics">Choose a chore <span aria-hidden="true">↓</span></a><a class="text-link" href="/guides/">All buying guides</a></div><p class="hero-purpose">Source-linked guidance. No hands-on testing claimed.</p></div><figure class="home-life"><img src="/editorial/home-hero-living-v1.webp" width="1536" height="1024" fetchpriority="high" alt="A reader and resting dog in a sunlit living room opening onto a garden."><figcaption>AI-generated home scene · not a product photograph</figcaption></figure></section>'''

def topics(categories):
 labels={'robots':('Everyday floors','Robot vacuums'),'floors':('Spills & sticky floors','Wet-dry floor care'),'laundry':('Laundry day','Washers & dryers'),'lawns':('The weekend lawn','Robot lawn mowers'),'pools':('Pool time','Pool cleaners'),'windows':('A clearer view','Window-cleaning robots'),'dishes':('After dinner','Dishwashers')}
 links=[]
 for i,(key,category) in enumerate(categories.items()):
  title,subtitle=labels[key]
  links.append(f'<a class="home-scene" href="/categories/{key}/"><span class="scene-photo scene-{i}" aria-hidden="true"></span><span class="scene-label"><span><strong>{escape(title)}</strong><small>{escape(subtitle)}</small></span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 12h16m-6-6 6 6-6 6"/></svg></span></a>')
 return '<section class="wrap home-topics" id="home-topics" aria-labelledby="home-topics-title"><div class="section-head"><div><h2 id="home-topics-title">What would you like off your list?</h2><p>Pick a scene. Find your next guide.</p></div></div><div class="home-scene-grid">'+''.join(links)+'<a class="home-scene home-scene-all" href="/guides/"><strong>Not sure<br>where to start?</strong><span>Browse all buying guides <span aria-hidden="true">→</span></span></a></div><p class="scene-disclosure">AI-generated scenes illustrate household tasks, not specific products.</p></section>'
