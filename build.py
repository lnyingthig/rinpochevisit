FB="https://www.facebook.com/share/1CNZdneKfU/?mibextid=wwXIfr"
WA="https://wa.me/61XXXXXXXXX"      # TODO: replace with the association's WhatsApp number
TT="https://www.tiktok.com/@your_account"  # TODO: replace with your TikTok page
NAV=[("index","Home"),("about","Rinpoche"),("schedule","Schedule"),("book","House visits"),("contact","Contact")]
def page(f,title,body):
    nav="".join(f'<a href="{k}.html"{" aria-current=page" if k==f else ""}>{v}</a>' for k,v in NAV)
    open(f+".html","w").write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Longchen Nyingthig Association Perth</title><meta name="description" content="Longchen Nyingthig Association Perth welcomes H.E. Kyabje Gonpo Tulku Rinpoche to Australia, December 2026 to January 2027.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css"></head><body>
<header><a class="brand" href="index.html">Longchen Nyingthig Association<small>Perth, Western Australia</small></a>
<button id="menu" aria-label="Menu" aria-expanded="false">Menu</button><nav id="nav">{nav}</nav></header>
<main>{body}</main>
<footer><p>Longchen Nyingthig Association, Perth</p><p class="soc"><a href="{FB}">Facebook</a><a href="{WA}">WhatsApp</a><a href="{TT}">TikTok</a></p></footer>
<script src="js/main.js"></script></body></html>''')

page("index","Welcome",f'''<section class="hero"><div><h1>Welcome H.E. Kyabje Gonpo Tulku Rinpoche to Perth</h1>
<p class="lead">The Longchen Nyingthig Association invites you to receive blessings, teachings and guidance during Rinpoche’s Australian visit, 16 December 2026 to 30 January 2027.</p>
<p><a class="btn" href="schedule.html">See the schedule</a> <a class="btn alt" href="book.html">Book a house visit</a></p></div>
<img src="images/poster.png" alt="Poster of the Australian visit of H.E. Kyabje Gonpo Tulku Rinpoche" width="470" height="836"></section>
<section class="feature"><h2>Public Soenjang and fundraising dinner</h2><p class="big">Sunday 3 January 2027, Vastro, Perth</p><p>Everyone is warmly invited. Follow our Facebook page for ticket and timing updates.</p></section>
<section class="cols"><div><h3>Arrival</h3><p>17 December. Airport reception and welcome dinner with a cultural program.</p></div>
<div><h3>Longchen Sungbum</h3><p>19 December. Inauguration of the sacred Longchen Sungbum.</p></div>
<div><h3>Ngöndro</h3><p>21 to 23 December. Preliminary practice sessions, 8:00 to 10:00 am.</p></div></section>''')

page("about","Rinpoche",'''<h1>H.E. Gonpo Tulku Rinpoche</h1><div class="two"><div class="prose">
<h2>Birth</h2><p>Rinpoche is recognised as the 26th abbot of Dzongchen Shrisingha University in Kham, Tibet, and the reincarnation of Khenchen Jigme Yonten Gonpo. He was born on the 10th day of the eighth month in the 1976 Bhutanese calendar, in a village near Chophel, Tashiyangtse, eastern Bhutan.</p>
<p>From an early age he was guided in the basics of Buddhist texts by his grandparents. Accounts from the community describe an early gift for memorising scriptures and a deep, quiet devotion.</p>
<h2>Recognition</h2><p>Lama Gyelwang Nyima had a vivid dream about the child, and sought confirmation from H.H. the Eighth Dodrupchen Rinpoche, who affirmed that the child was the reincarnation of Khenchen Jigme Yonten Gonpo. He was later enthroned at Jigme Dorji Wangchuck Memorial Stupa in Thimphu, and at Deorali Chorten Gonpa in Sikkim, India.</p>
<p>Read the full biography on the <a href="images/biography.jpg">original biography sheet</a>.</p></div>
<img src="images/biography.jpg" alt="Biography sheet of H.E. Gonpo Tulku Rinpoche" width="480" height="680"></div>''')

S=[("Perth",[("Wed 16 Dec","Bhutan to Bangkok","Departure."),("Thu 17 Dec","Arrival in Perth","Airport reception, then dinner at Zimchung with a cultural program."),("Fri 18 Dec","Rest day","Private rest."),("Sat 19 Dec","Longchen Sungbum inauguration","Followed by a visit to Kings Park in the afternoon."),("Sun 20 Dec","Rottnest Island","Excursion, then an evening house visit and dinner."),("Mon 21 to Wed 23 Dec","Ngöndro","Preliminary practices, 8:00 to 10:00 am. 22 Dec includes the offering of Ku Sung Thug Mendrel and dinner."),("Thu 24 to Sun 27 Dec","House visits and local tours","Includes Fremantle Museum. Book via House visits.")]),
("Regional Western Australia",[("Mon 28 and Tue 29 Dec","Kalgoorlie","Programs arranged by the local team."),("Wed 30 and Thu 31 Dec","Esperance","Programs arranged by the local team."),("Mon 4 and Tue 5 Jan","Busselton","Programs arranged by the local team.")]),
("Perth, round two",[("Fri 1 Jan","Return to Perth",""),("Sat 2 Jan","Rest day and house visit","Drametse Group."),("Sun 3 Jan","Public Soenjang and fundraising dinner","Venue: Vastro, Perth. Open to all."),("Wed 6 to Fri 16 Jan","House visits, Kago and Jabthrue, GKO","Includes a members’ dinner with Rinpoche on 16 Jan. Venue to be confirmed.")]),
("Brisbane and New South Wales",[("Sun 17 to Sat 30 Jan","Brisbane and NSW programs","Public program (tentatively Soenjang) on 23 Jan, teachings, tours and cultural programs. Details to follow.")])]
b='<h1>Schedule</h1><p class="lead">Dates may change. Check our Facebook page for the latest updates.</p>'
for g,rows in S:
    b+=f'<h2>{g}</h2><div class="tl">'+"".join(f'<div class="row"><b>{d}</b><div><strong>{t}</strong><p>{x}</p></div></div>' for d,t,x in rows)+'</div>'
page("schedule","Schedule",b)

page("book","House visits",'''<h1>Book a house visit</h1><p class="lead">House visits are available between 24 December and 15 January, outside the dates listed as public programs. Choose a time below.</p>
<div class="box"><!-- Google Calendar Appointment Scheduling begin -->
<link href="https://calendar.google.com/calendar/scheduling-button-script.css" rel="stylesheet">
<script src="https://calendar.google.com/calendar/scheduling-button-script.js" async></script>
<script>
(function() {
  var target = document.currentScript;
  window.addEventListener('load', function() {
    calendar.schedulingButton.load({
      url: 'https://calendar.google.com/calendar/appointments/AcZssZ0oXYOHte_lcD1rbMtADTi9ZcH75wa1uwHSH7E=?gv=true',
      color: '#039BE5',
      label: 'Book an appointment',
      target,
    });
  });
})();
</script>
<!-- end Google Calendar Appointment Scheduling --></div>
<p>If the button does not appear, message us on WhatsApp or Facebook.</p>''')

page("contact","Contact",f'''<h1>Contact us</h1><p class="lead">Questions about the visit, the Soenjang or house visits? Reach the association here.</p>
<div class="cols"><div><h3>Facebook</h3><p><a href="{FB}">Visit our page</a></p></div><div><h3>WhatsApp</h3><p><a href="{WA}">Send a message</a></p></div><div><h3>TikTok</h3><p><a href="{TT}">Watch updates</a></p></div></div>''')
