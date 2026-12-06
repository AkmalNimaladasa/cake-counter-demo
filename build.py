from pathlib import Path
from html import escape as E
from urllib.parse import quote
R=Path(__file__).resolve().parent
IG='https://www.instagram.com/'
HANDLE=IG+'thecakecounterlk/'
WA='https://wa.me/94765438147'
MENU={'index':'Home','collection':'Cakes & confections','occasions':'Weddings','gallery':'Gallery','order':'Enquire'}
MEDIA={
 'tiramisu':('Two rounded cakes layered with cream and dusted with cocoa','p/DeY3cxCkSYh'),
 'wedding':('Two-tier wedding cake with peach and pink flowers','p/DeY3o3rRcAp'),
 'chocolate':('Slices of triple dark chocolate cake with chocolate filling','reel/DbgWLAMKlEY'),
 'macarons':('Rows of assorted macarons with colourful fillings','reel/C04s32oIOBu'),
 'cookies':('Pastel baby-themed sugar cookies in a gift box','p/DeY3QPaxRop'),
 'cupcakes':('Pastel floral cupcakes and decorated sugar cookies','p/DeY4F0UEZXI'),
 'berries':('Fresh strawberries, blueberries and grapes on a cream cake','p/DeY0yvyxmcL'),
 'red':('Wedding cake with red fondant details and peach flowers','p/DeY2mXgRvL5'),
 'petals':('Pale blue cake hand-painted with purple floral details','p/DbqQ4keKRsv'),
 'collection':('Heart-shaped pink cake next to blue and chocolate cakes','p/DeY12ihkRBQ'),
 'table':('Celebration dessert table with a tall pastel cake','p/DLCRcC8ooFT'),
 'cups':('Individual tiramisu boxes dusted with cocoa','reel/DdCMVjYozQd'),
 'white':('Pale painted cake with white flowers and foliage','p/DeY24K1xSId'),
 'tiramisu-1':('Tiramisu cakes photographed from above with cocoa and piped cream','p/DeY3cxCkSYh'),
 'chocolate-detail':('Close-up of the layers in a slice of triple dark chocolate cake','reel/DbgWLAMKlEY'),
 'table-1':('Tiered ivory wedding cake with floral decorations','p/DLCRcC8ooFT'),
 'table-2':('White cake decorated with flowers and trailing greenery','p/DLCRcC8ooFT'),
 'table-3':('Tiered celebration cake and individually boxed treats','p/DLCRcC8ooFT'),
 'table-4':('Two themed celebration cakes on white stands','p/DLCRcC8ooFT'),
 'table-5':('Painted tiered cake topped with a golden deer','p/DLCRcC8ooFT'),
 'table-6':('Pastel cake with flowers and matching sweets','p/DLCRcC8ooFT'),
 'table-7':('Tiered wedding cake with sculpted white flowers at a reception','p/DLCRcC8ooFT'),
 'table-8':('Close-up of assorted macarons arranged in boxes','p/DLCRcC8ooFT'),
 'collection-1':('Layered cake with piped cream and orange decorations','p/DeY12ihkRBQ'),
 'cupcakes-1':('Pastel cake with boxes of decorated cupcakes and cookies','p/DeY4F0UEZXI'),
 'cake-forty':('Two-tier chocolate celebration cake beside cocoa-dusted dessert boxes','reel/DdCMVjYozQd'),
}
def img(k):
 return f'<img src="assets/{k}.webp" alt="{E(MEDIA[k][0],quote=True)}" loading="lazy" decoding="async" width="640" height="640">'
def button(label,url='order.html',style=''):
 return f'<a href="{url}" class="btn {style}">{E(label)}</a>'
def order(kind):
 return 'order.html?type='+quote(kind)
def head(k,a,b=''):
 return f'<div class="head reveal"><span class="eyebrow">{k}</span><h2>{a}</h2><p>{b}</p></div>'
def sub(k,a,b):
 return f'<section class="subhero"><span class="eyebrow">{k}</span><h1>{a}</h1><p>{b}</p></section>'
def cards(rows,style=''):
 return '<div class="grid '+style+'">'+''.join(f'<article class="card reveal"><a class="visual" href="{link}" aria-label="{E(name,quote=True)}">{img(k)}</a><div class="cardtext"><h3>{name}</h3><p>{copy}</p><a class="textlink" href="{link}">Ask about this</a></div></article>' for k,name,copy,link in rows)+'</div>'
def wall(items):
 return '<div class="gallery">'+''.join(f'<a href="{IG+MEDIA[k][1]}/" target="_blank" rel="noopener noreferrer">{img(k)}</a>' for k in items)+'</div>'
def film(clips):
 tiles=[]
 for asset,code,name in clips:
  title=f'film-{asset}-title'
  tiles.append(f'<figure class="reel"><video src="assets/film-{asset}.mp4" poster="assets/film-{asset}.webp" muted loop playsinline preload="none" aria-labelledby="{title}"></video><figcaption id="{title}"><a class="textlink" href="{IG}reel/{code}/" target="_blank" rel="noopener noreferrer">{E(name)}</a></figcaption></figure>')
 return '<div class="films"><button class="btn film-toggle" type="button" hidden>Pause reels</button><div class="film-grid">'+''.join(tiles)+'</div></div>'
def doc(key,body):
 links=''.join(f'<a href="{k}.html" {"aria-current=page" if k==key else ""}>{label}</a>' for k,label in MENU.items())
 footer=f'<footer class="footer"><div class="wrap"><p><a class="brand" href="index.html">The Cake Counter</a><br>Unofficial website concept, not operated by The Cake Counter LK.</p><p><a href="{HANDLE}">Instagram & photo credits</a><a href="{WA}">WhatsApp</a></p></div></footer>'
 (R/f'{key}.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#2d1b22"><meta name="description" content="An independent website concept for The Cake Counter LK, a Colombo home bakery for custom cakes and confections."><title>{MENU[key]} | The Cake Counter LK</title><link rel="stylesheet" href="assets/atelier.css"><script src="assets/app.js" defer></script></head><body><a class="sr" href="#main">Skip to content</a><header class="nav"><div class="wrap"><a class="brand" href="index.html">The Cake Counter</a><button class="nbtn" aria-expanded="false" aria-controls="navlinks">Menu</button><nav class="links" id="navlinks" aria-label="Main">{links}</nav>{button('Enquire','order.html','gold')}</div></header><div class="announce">Made to order in Colombo · Pre-orders via WhatsApp</div><main id="main">{body}</main>{footer}{'' if key=='order' else '<a class="btn dock" href="order.html">WhatsApp enquiry</a>'}</body></html>''')
products=[
 ('tiramisu-1','Tiramisu','Soft layers, a veil of cocoa, and an elegant finish. Ask about cake or cup options.',order('Tiramisu')),
 ('chocolate-detail','Triple dark chocolate','Dark chocolate cake layered with silky chocolate filling.',order('Chocolate cake')),
 ('table-8','Assorted macarons','A little colour for the dessert table. Ask about current flavours and box sizes.',order('Macarons')),
 ('cookies','Custom sugar cookies','Individually decorated cookies for celebrations and gifting.',order('Cookies or cupcakes')),
 ('cupcakes','Cupcakes','Colour-matched cupcakes and decorated pieces for your table.',order('Cookies or cupcakes')),
 ('petals','Custom cakes','Share your occasion, colour palette, size, and design ideas.',order('Custom cake')),
]
weddings=[
 ('table-1','Wedding cakes','Discuss the tiers, finish, and flowers that will suit your celebration.',order('Wedding cake')),
 ('red','Statement finishes','A bold palette or a softer floral look. Bring a reference and a date.',order('Wedding cake')),
 ('table','Dessert tables','Pair the centrepiece with macarons, cupcakes, or dessert cups.',order('Dessert table')),
]
home_products=[(photo,*product[1:]) for photo,product in zip(('cups','chocolate','macarons'),products)]
page_reels={
 'index': [('cups','DdCMVjYozQd','Tiramisu dessert cups')],
 'collection': [('chocolate','DbgWLAMKlEY','The triple dark chocolate cake')],
 'occasions': [('cupcakes','DeY4F0UEZXI','Floral cupcakes and decorated cookies')],
 'gallery': [('festive-confections','DS76vS6iCp2','Festive cake, macarons and decorated cookies')],
 'order': [('macarons','C04s32oIOBu','Assorted macaron boxes')],
}

def page_films(key):
 label=E(MENU[key]+' reels',quote=True)
 return f'<section class="section paper page-films" aria-label="{label}"><div class="wrap">{film(page_reels[key])}</div></section>'

doc('index',f'''
<section class="hero"><picture class="hero-media"><source media="(max-width: 650px)" srcset="assets/hero-mobile.webp"><img src="assets/hero.webp" alt="{MEDIA['tiramisu'][0]}" fetchpriority="high" width="1700" height="1480"></picture><div class="copy"><div class="eyebrow">A Colombo cake studio</div><h1>The sweet<br><em>centre of it.</em></h1><p>Custom cakes, tiramisu, and confections for the moments you want to remember.</p><div class="actions">{button('See the collection','collection.html','gold')}{button('Plan a cake','order.html','ghost')}</div></div><button class="motion" type="button">Pause motion</button></section>
{page_films("index")}
<div class="ticker caps"><span>Custom cakes</span><span>Tiramisu</span><span>Macarons</span><span>Wedding cakes</span></div>
<section class="section"><div class="wrap">{head('The collection','A slice of something special.','From cocoa-dusted tiramisu to little boxes of colour.')}{cards(home_products,'bar-tiles')}</div></section>
<section class="section dark"><div class="wrap split reveal">{img('wedding')}<div><div class="eyebrow">Weddings & celebrations</div><h2>A cake that feels like your day.</h2><p>Start with your date, guest count, and a design you love. Bring the cake and smaller sweets together around one idea.</p>{button('Explore wedding cakes','occasions.html','gold')}</div></div></section>
<section class="section blush"><div class="wrap">{head('From the studio','The details make it.','See the colours, finishes, and little things that inspired this collection.')}{wall(['white','table-3','berries','table-5','table-6','table-4','collection','table-2'])}<p style="text-align:center">{button('See the gallery','gallery.html')}</p></div></section>''')
doc('collection',sub('Cakes & confections','Find your flavour.','Browse the collection, then ask about availability and pricing on WhatsApp.')+page_films('collection')+f'<section class="section"><div class="wrap">{cards(products)}</div></section>')
doc('occasions',sub('The wedding edit','Made for the moment.','From a softly painted cake to a table of bite-sized confections.')+page_films('occasions')+f'<section class="section"><div class="wrap">{cards(weddings)}</div></section><section class="section dark"><div class="wrap split reveal">{img("table-7")}<div><div class="eyebrow">Before you enquire</div><h2>Bring the date and the details.</h2><p>Share your guest count, venue area, and a reference if you have one. The bakery can advise on availability and what works for the event.</p>{button("Check a date",order("Wedding cake"),"gold")}</div></div></section>')
doc('gallery',sub('Cake Counter gallery','Up close.','Photos and reels from The Cake Counter’s own Instagram.')+page_films('gallery')+f'<section class="section"><div class="wrap"><span class="ig-label">Tap a photo to see its original post</span>{wall(["collection-1","cupcakes-1","cake-forty"])}</div></section>')
options=['Custom cake','Wedding cake','Tiramisu','Chocolate cake','Macarons','Cookies or cupcakes','Dessert table','Something else']
doc('order',sub('Pre-orders via WhatsApp','Tell us what you’re planning.','Put your request together, preview it, then send it to The Cake Counter on WhatsApp.')+page_films('order')+f'''
<section class="section"><div class="wrap form-wrap"><div class="panel"><h2>Your enquiry</h2><form id="request"><div class="fields">
<label>Name<input name="name" required maxlength="80" autocomplete="name"></label>
<label>What are you looking for?<select name="type" required><option value="">Choose one</option>{''.join(f'<option>{x}</option>' for x in options)}</select></label>
<label>Order or event date<input type="date" name="date" required></label>
<label>Servings or units<input type="number" name="guests" required min="1" max="9999" step="1" inputmode="numeric"></label>
<label class="wide">Flavour, design, or event details<textarea maxlength="500" rows="4" name="notes"></textarea></label></div>
<div class="form-submit"><button class="btn" type="submit">Preview enquiry</button></div><p>Nothing is sent automatically. The bakery confirms availability and pricing.</p>
<pre class="draft" id="draft" hidden tabindex="-1" aria-live="polite"></pre><a class="btn" id="whatsapp" target="_blank" rel="noopener noreferrer" hidden>Open WhatsApp</a></form></div>
<aside class="panel"><h3>Find The Cake Counter</h3><p>Colombo, Sri Lanka<br><a class="textlink" href="{WA}">076 543 8147 on WhatsApp</a></p><iframe class="map" loading="lazy" title="Map of Colombo, Sri Lanka" src="https://maps.google.com/maps?q=Colombo%2C%20Sri%20Lanka&amp;z=12&amp;output=embed"></iframe><p><a class="textlink" href="https://www.google.com/maps/search/?api=1&amp;query=Colombo%2C%20Sri%20Lanka">Open Colombo in Google Maps</a></p><small>This shows the service area, not a shop. Ask the bakery for pickup details.</small></aside></div></section>''')
