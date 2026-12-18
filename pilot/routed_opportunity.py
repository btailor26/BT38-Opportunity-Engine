"""Integrated public research -> contact gate -> real 3s content fallback. No publishing."""
import datetime as dt, concurrent.futures as cf, ipaddress, json, re, socket, sqlite3, subprocess, urllib.parse as up
from pathlib import Path
from urllib.robotparser import RobotFileParser
import requests, trafilatura, tldextract, dns.resolver
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas

OUT=Path("routed-pilot"); OUT.mkdir(exist_ok=True)
NOW=dt.datetime.now(dt.timezone.utc)
BOT="BT38OpportunityResearch/1.0"
PSL=tldextract.TLDExtract(suffix_list_urls=())
def domain(url):
    d=PSL(up.urlsplit(url).hostname or "")
    return d.top_domain_under_public_suffix
COMMUNITY={"reddit.com","shopify.com","amazon.co.uk"}
SOCIAL={"linkedin.com","facebook.com","instagram.com","tiktok.com","youtube.com","x.com","twitter.com"}
GENERIC={"gmail.com","outlook.com","hotmail.com","yahoo.com","icloud.com","proton.me","aol.com"}
QUERIES=[
 ("company","UK ecommerce retailer warehouse automation inventory systems investment expansion company news","month"),
 ("company","UK ecommerce warehouse management software request for proposal supplier tender December 2026","month"),
 ("company","UK ecommerce retailer operations manager warehouse systems project recruitment December 2026","month"),
 ("linkedin","site:linkedin.com/posts ecommerce warehouse inventory software operations improvement December 2026 UK","month"),
 ("linkedin","site:linkedin.com/jobs ecommerce operations warehouse systems project Leicester December 2026","month"),
 ("content","site:community.shopify.com stocktake inventory discrepancies stock Shopify","month"),
 ("content","site:reddit.com/r/shopify stock sync overselling inventory help","week"),
 ("content","site:community.shopify.com inventory returns Shopify POS issues","month")]
FIT=re.compile(r"\b(inventory|warehouse|fulfil[l]?ment|stock|ecommerce|e-commerce|order management|shipping|returns|wms|erp)\b",re.I)
BUY=re.compile(r"\b(invitation to tender|request for proposal|request for quotation|inviting (?:bids|proposals|suppliers)|seeking (?:a )?(?:supplier|provider|proposals)|seeking proposals|looking for (?:a )?(?:software supplier|implementation partner))\b",re.I)
ROLE=re.compile(r"^(info|hello|contact|sales|enquiries|enquiry|office|business|procurement|purchasing|tenders|commercial|partnerships|support|customerservice|customer.service|reception)$",re.I)
EMAIL=re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")
def find(case):
    lane,term,period=case
    try:
        p={"q":term,"format":"json","language":"en","time_range":period,"categories":"general"}
        # Ask SearXNG for Google on company/person discovery; fall back to other configured engines if blocked.
        if lane in ("company","linkedin"):
            r=requests.get("http://127.0.0.1:8080/search",params={**p,"engines":"google"},timeout=18)
            rows=r.json().get("results",[]) if r.ok else []
        else: rows=[]
        if not rows:
            r=requests.get("http://127.0.0.1:8080/search",params=p,timeout=25);r.raise_for_status();rows=r.json().get("results",[])
        return [{"url":x.get("url",""),"title":x.get("title",""),"snippet":x.get("content",""),"lane":lane,"engine":x.get("engine")} for x in rows[:12]]
    except Exception as e:
        print("SOURCE_ERROR",lane,type(e).__name__,flush=True);return []
def safe(url):
    try:
        p=up.urlsplit(url)
        if p.scheme not in ("http","https") or not p.hostname or p.username or p.password or p.port not in (None,80,443):return False
        return all(ipaddress.ip_address(x[4][0]).is_global for x in socket.getaddrinfo(p.hostname,p.port or (443 if p.scheme=="https" else 80)))
    except Exception:return False
def get(url):
    if not safe(url):return None
    p=up.urlsplit(url)
    try:
        h={"User-Agent":BOT}
        ro=requests.get(f"{p.scheme}://{p.netloc}/robots.txt",headers=h,timeout=6,allow_redirects=False)
        if ro.ok:
            parser=RobotFileParser();parser.parse(ro.text.splitlines())
            if not parser.can_fetch(BOT,url):return None
        elif ro.status_code not in (404,410):return None
        r=requests.get(url,timeout=12,headers=h,allow_redirects=False)
        if r.is_redirect:
            nxt=up.urljoin(url,r.headers.get("Location",""))
            if domain(nxt)!=domain(url) or not safe(nxt):return None
            r=requests.get(nxt,timeout=10,headers=h,allow_redirects=False)
        if r.ok and "text/html" in r.headers.get("Content-Type","") and len(r.content)<5_000_000:return r
    except Exception:pass
    return None
def extract(result):
    url=result["url"]; d=domain(url)
    if not d:return None
    if result["lane"]=="linkedin":
        # Public search signals only; no login, protected pages or personal email collection.
        return {**result,"route":"person/company research only","verified":False,"reason":"Public search result; confirm employer and current position using employer website."}
    response=get(url)
    if response is None:return None
    data=trafilatura.bare_extraction(response.text,url=response.url,include_comments=False,with_metadata=True)
    if not data:return None
    rec=data.as_dict() if hasattr(data,"as_dict") else data
    content=rec.get("text") or rec.get("raw_text") or ""
    if not FIT.search(content[:9000]):return None
    try:age=(NOW.date()-dt.date.fromisoformat(str(rec.get("date"))[:10])).days
    except ValueError:age=None
    if age is None or age<0 or age>30:return None
    title=rec.get("title") or result["title"]
    record={"url":response.url,"title":title,"domain":d,"date":str(rec.get("date"))[:10],"lane":result["lane"],"engine":result.get("engine"),"verified":True}
    if d in COMMUNITY or result["lane"]=="content":
        return {**record,"route":"content","use":"Public operational topic, not a verified business or buyer."}
    if d in SOCIAL:return {**record,"route":"person/company research only"}
    # Company contact candidate: public, role-based, matching official site domain; never guess.
    soup=BeautifulSoup(response.text,"html.parser")
    origin=f"{up.urlsplit(response.url).scheme}://{up.urlsplit(response.url).netloc}"
    links=[]
    for a in soup.find_all("a",href=True):
        name=a.get_text(" ",strip=True).lower();href=up.urljoin(response.url,a["href"])
        if domain(href)==d and re.search(r"\b(contact|enquiries|about us|procurement)\b",name) and href not in links:links.append(href)
    home=get(origin+"/")
    if home:
        for a in BeautifulSoup(home.text,"html.parser").find_all("a",href=True):
            name=a.get_text(" ",strip=True).lower();href=up.urljoin(home.url,a["href"])
            if domain(href)==d and re.search(r"\b(contact|enquiries|about us|procurement)\b",name) and href not in links:links.append(href)
    contact_pages=[response]+([home] if home else [])
    for link in links[:2]:
        c=get(link)
        if c:contact_pages.append(c)
    for c in contact_pages:
        for address in sorted(set(EMAIL.findall(c.text))):
            local,host=address.lower().split("@",1)
            if host in GENERIC or host!=d or not ROLE.fullmatch(local):continue
            try:
                mx=dns.resolver.resolve(host,"MX",lifetime=5)
                if not any(str(x.exchange)!="." for x in mx):continue
            except Exception:continue
            record.update(contact=address.lower(),contact_url=c.url,domain_mx=True,mailbox_delivery="not tested")
            break
        if record.get("contact"):break
    record["route"]="company research"
    record["reason"]="Published company mailbox is not evidence of buying intent or mailbox deliverability."
    if BUY.search(title+" "+content[:4500]) and record.get("contact"):
        record["route"]="purchase intent / human qualification"
        record["reason"]="Explicit purchase wording and a published same-domain role mailbox; buyer identity, deadline and eligibility still require review."
    return record

def fallback(topic):
    # A real giveaway, not a promise of a nonexistent file.
    pdf=OUT/"BT38-stock-accuracy-checklist.pdf"
    c=canvas.Canvas(str(pdf),pagesize=(595,842))
    c.setFillColorRGB(.05,.14,.20);c.rect(0,710,595,132,fill=1,stroke=0)
    c.setFillColorRGB(1,1,1);c.setFont("Helvetica-Bold",28);c.drawString(46,780,"Stock Accuracy Checklist")
    c.setFont("Helvetica",12);c.drawString(46,750,"Five checks before your next busy trading day")
    checks=[("One stock authority","Choose which system owns stock for each SKU and location."),
      ("Check the last unit","Compare available stock on every connected sales channel."),
      ("Reserve at order placement","Confirm sales reserve stock before a parcel is dispatched."),
      ("Separate returns from saleable stock","Inspect returned stock before making it available again."),
      ("Audit exceptions","Record quantity, SKU, location and the event that changed it.")]
    y=670
    for title,desc in checks:
        c.setFillColorRGB(.08,.25,.28);c.rect(46,y-3,13,13,fill=0,stroke=1);c.setFont("Helvetica-Bold",16);c.drawString(75,y,title)
        c.setFillColorRGB(.1,.16,.20);c.setFont("Helvetica",11);c.drawString(75,y-24,desc);y-=93
    c.setFont("Helvetica",10);c.drawString(46,105,"BT38 | Use this guide to review your operations before making changes.")
    c.save()
    # 90 original animated frames, vertical 1080 x 1920, 30fps, readable CTA throughout.
    font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    def txt(draw,position,label,size,color):
        draw.text(position,label,font=ImageFont.truetype(font,size),fill=color,anchor="mm")
    movie=OUT/"BT38-stock-reel-3s.mp4"
    command=["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-an","-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(movie)]
    p=subprocess.Popen(command,stdin=subprocess.PIPE)
    for i in range(90):
        im=Image.new("RGB",(1080,1920),"#10292d");d=ImageDraw.Draw(im)
        txt(d,(500,420),"STOCK WRONG?",88,"#ffffff")
        txt(d,(500,550),"ONE ITEM. TWO SALES.",55,"#a4eacc")
        for j,(x,label) in enumerate(((285,"SHOP"),(715,"ONLINE"))):
            d.rounded_rectangle((x-185,665,x+185,1030),30,fill="#e7f3ef")
            txt(d,(x,730),label,43,"#163c3f")
            d.rounded_rectangle((x-90,797,x+90,925),13,fill="#c98c45")
            d.line((x,797,x,925),fill="#704d24",width=7)
            txt(d,(x,981),"1 IN STOCK" if i<36 or j==0 else "SOLD",38,"#163c3f")
        d.rounded_rectangle((75,1090,925,1295),30,fill="#bbf4ad")
        txt(d,(500,1155),"DM STOCK",92,"#11302e")
        txt(d,(500,1237),"FREE STOCK CHECKLIST",39,"#11302e")
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait()!=0:raise RuntimeError("FFmpeg failed")
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate,pix_fmt:format=duration","-of","json",str(movie)]))
    st=probe["streams"][0];duration=float(probe["format"]["duration"])
    assert st["width"]==1080 and st["height"]==1920 and st["r_frame_rate"]=="30/1" and duration==3.0 and pdf.stat().st_size>1000
    return {"status":"rendered / not posted","source":topic["url"] if topic else None,"topic_match":"stock accuracy education","cta":"DM STOCK to receive the free Stock Accuracy Checklist","file":movie.name,"giveaway":pdf.name,"qa":probe,"publish":"blocked: no account connected or posting authorisation"}

with cf.ThreadPoolExecutor(max_workers=4) as pool: groups=list(pool.map(find,QUERIES))
unique={}
for group in groups:
    for x in group:
        if x["url"] and FIT.search(x["title"]+" "+str(x["snippet"])):unique.setdefault(x["url"].split("?")[0],x)
# Bound test load, keep channels distinct.
selected=[]
for lane in ("company","linkedin","content"):
    selected.extend([x for x in unique.values() if x["lane"]==lane][:8])
with cf.ThreadPoolExecutor(max_workers=5) as pool:rows=[x for x in pool.map(extract,selected) if x]
leads=[x for x in rows if x["route"]=="purchase intent / human qualification"]
# No automatic outreach. Even a candidate requires verification of actual buyer and eligibility.
qualified=[] # No identity/deadline/budget verification has been confirmed by a human.
stock=[x for x in rows if x["route"]=="content" and re.search(r"stock|inventory",x["title"],re.I)]
report={"time":NOW.isoformat(),"company_candidates":[x for x in rows if x["route"] in ("company research","purchase intent / human qualification")],"linkedin_research":[x for x in rows if x["route"]=="person/company research only"],"content_signals":[x for x in rows if x["route"]=="content"],"confirmed_opportunities":qualified,"fallback":fallback(stock[0] if stock else None),"external_actions":0}
# Evidence status is separate from prospect status. Never count research rows as qualified.
(OUT/"decision.json").write_text(json.dumps(report,indent=2))
db=sqlite3.connect(OUT/"decision.sqlite")
db.execute("CREATE TABLE decision (route TEXT, source TEXT, record TEXT)")
for row in rows:db.execute("INSERT INTO decision VALUES (?,?,?)",(row["route"],row["url"],json.dumps(row)))
db.execute("INSERT INTO decision VALUES (?,?,?)",("fallback",report["fallback"]["source"],json.dumps(report["fallback"])))
db.commit();db.close()
print("ROUTED_LIVE_REPORT "+json.dumps(report,ensure_ascii=False),flush=True)
