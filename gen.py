# -*- coding: utf-8 -*-
# Assembles index.html for the Flames restructure: "المنيو هو الموقع".
import io, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

MENU = [
 ("أومليت وسكرامبلد","تقدم مع بطاطس الروتردام والتوست المحمص","a/d9.webp",[
  ("تريو أومليت","Trio Omelette","أومليت مع مكس شيز",38,"a/d9.webp"),
  ("نيو مكسيكو أومليت","New Mexico Omelette","أومليت مكسيكي مع تشيلي بيف ومكس شيز",43,None),
  ("بسطرمة أومليت","Omelette Pasterma","أومليت مع شرائح البسطرمة",35,None),
  ("سجق أومليت","Omelette Sojouk","أومليت مع قطع السجق الشرقي",35,None),
  ("اسموكد بيف أومليت","Omelette Smoked Beef","أومليت مع اسموكد بيف",35,None),
  ("بسطرمة اسكرامبلد","Scrambled Pasterma","بيض اسكرامبلد مع شرائح البسطرمة",35,None),
  ("سجق اسكرامبلد","Scrambled Sojouk","بيض اسكرامبلد مع قطع السجق الشرقي",37,None)]),
 ("صني سايد","يقدم مع التوست المحمص","a/d2.webp",[
  ("فارمر صني سايد","Farmer Sunny Side","على اسكيليت مع بطاطس الروتردام والسموكد بيف وتشيز صوص",49,"a/d6.webp"),
  ("كروك مدام","Croque Madame","توست محمص محشو بسموكد تركي وايت صوص ومكس تشيز، وبيض صني سايد وبشاميل",49,None),
  ("كلاسيك صني سايد","Classic Sunny Side","بيض صني سايد يقدم مع التوست المحمص",27,"a/d2.webp")]),
 ("كومبو","","a/d10.webp",[
  ("هيلثي كومبو","Healthy Combo","فريش فروت، أوتس، كوكيز شوفان، زبادي، عصير فريش",38,None),
  ("أورينتال كومبو","Oriental Combo","أومليت، فول، جبنة، زبادي، سلطة، عيش",43,None),
  ("فلامز كومبو","Flames Combo","ميكسيكان هوت دوج، اسموكد بيف، اسموكد تركي، أومليت، توست",53,"a/d10.webp"),
  ("أمريكان كومبو","American Combo","اسموكد بيف، فرنكفورتر، شيدر، زبدة، مربى، عسل، توست، شاي بالبن",53,None)]),
 ("ساندويتشات","","a/d3.webp",[
  ("تشيستو","Chisto","جريلد تشيكن، موزاريلا، بيستو",53,"a/d1.webp"),
  ("بيكو رول","Pico Roll","رول تورتيا محشو بأومليت بسطرمة ومكس شيز",45,"a/d8.webp"),
  ("فرايدي كلوب","Friday Club","جريلد تشيكن، اسموكد بيف، شيدر، مايونيز، طماطم",52,"a/d3.webp"),
  ("ليون","Lyon","فرينش توست محشو بالسموكد تركي والشيدر",45,None),
  ("سان ستيفانو","San Stefano","رول تورتيا محشو بأومليت السجق ومكس شيز",44,None),
  ("ميلتي ويتش","Melty Wich","بسطرمة مع موزاريلا في العيش الشامي",40,"a/d7.webp")]),
 ("كروسان","","",[
  ("سموكد بيف","Smoked Beef Croissant","",29,None),
  ("سموكد تركي","Smoked Turkey Croissant","",29,None),
  ("شيدر","Cheddar Croissant","",25,None),
  ("شوكليت","Chocolate Croissant","",23,None),
  ("سادة","Classic Croissant","",15,None)]),
 ("فول وجبنة","","",[
  ("فيتا نابلس","Feta Nablus","فيتا بالنعناع وزيت الزيتون",15,None),
  ("فول","Foul","زبدة، زيت زيتون، اسكندراني",17,None),
  ("تشيز لافرز","Cheese Lovers","شيدر أصفر، شيدر أحمر، رومي، فيتا",35,None)]),
]

def dish(name, en, desc, price, img):
    data = ' data-img="%s"' % img if img else ""
    d = '<p class="dd">%s</p>' % desc if desc else ""
    fig = ('<figure class="dp"><img src="%s" alt="%s" loading="lazy"></figure>' % (img, name)) if img else '<figure class="dp"></figure>'
    return '''<article class="dish"%s tabindex="0">
 <div class="dr">
  <div class="dt"><b>%s</b><span class="en" dir="ltr">%s</span></div>
  <span class="dots" aria-hidden="true"></span>
  <span class="pr">%d<small>ج</small></span>
  <button class="add" type="button" data-name="%s" data-price="%d" aria-label="ضيف %s للطلب">+</button>
 </div>
 %s
 %s
</article>''' % (data, name, en, price, name, price, name, d, fig)

cats = []
for title, note, catimg, items in MENU:
    dishes = "\n".join(dish(*it) for it in items)
    cn = '<p class="cn">%s</p>' % note if note else ""
    ci = ' data-img="%s"' % catimg if catimg else ""
    cats.append('''<section class="cat"%s>
 <h3 class="ct"><span>%s</span><i>%d أصناف</i></h3>
 %s
%s
</section>''' % (ci, title, len(items), cn, dishes))
menu_html = "\n".join(cats)

def rd(p):
    return io.open(p, encoding="utf-8").read()

html = (rd("head_pre.html")
        + "<style>\n" + rd("style_a.css") + rd("style_b.css") + "\n</style>\n"
        + rd("body_pre.html").replace("@@MENU@@", menu_html)
        + rd("body_post.html")
        + '<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>\n'
        + '<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>\n'
        + "<script>\n" + rd("app.js") + "\n</script>\n</body>\n</html>\n")

io.open("index.html", "w", encoding="utf-8").write(html)
print("wrote index.html:", len(html), "bytes")
