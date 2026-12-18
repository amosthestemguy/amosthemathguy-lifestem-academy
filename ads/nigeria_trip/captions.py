import json
CTC,LIFE,IG,NSM="cmwv4uheo01fdmi86t5tsijm9","cmwv4tf7l01f5mi86y1jeo2qy","cmwv4u4ob01f9mi86xmixlmn4","cmwv9jfad03ermi863gb8w0ta"
US=["🗓 Live classes Mon–Thu 5, 6, 7 or 8 PM ET · Sat 12, 1, 2 or 3 PM ET","👉 Free placement assessment: {link}","📩 AmosTheMathGuy.com · Amos@amosthemathguy.com","💲 Live Class $300/month · 2026 Special $200/month · Small Group (Math + Science) $750/month"]
NG=["🏫 Schools: books for every class from Nursery 1 to SS 3, teacher training and free demos","📩 support@countingtocalculus.org · WhatsApp +234 810 844 1317"]
S=[
 ("NG01","https://media.posty.hu/v28Ba81nf6.mp4","2026-12-02T01:05:00Z",[CTC,NSM,IG],
  ["I met one of the best math students I've ever taught, in Yola. 🇳🇬","On Usaku FM 90.5, I shared what happened at the GEN Math competition: 33 schools, and a champion who answered 1 + 2 + 3 + … + 100 in seconds.","Talent is everywhere. Our job is to build the foundation so it can shine."],"#CountingToCalculus #Yola #Adamawa #MathTalent"),
 ("NG02","https://media.posty.hu/jMqRkZAlZx.mp4","2026-12-03T01:05:00Z",[CTC,IG],
  ["Mathematics is the easiest subject in the world. Here's why. 🧮","Math is not a grade-based subject. It is a mastery-based subject. You can't solve equations without fractions, so we find the gap and close it first.","From my interview on Usaku FM 90.5 in Yola, Nigeria."],"#CountingToCalculus #MathMastery #Yola"),
 ("NG03","https://media.posty.hu/2GZuuXuBdA.mp4","2026-12-04T01:05:00Z",[CTC,IG],
  ["Master these 4 topics and you'll be good at math. 📐","Place value, prime factorization, fractions and algebra. Every student we teach builds these first.","From my interview on Usaku FM 90.5 in Yola, Nigeria."],"#CountingToCalculus #MathFoundations #Algebra"),
 ("NG04","https://media.posty.hu/dx8xmEhHI8.mp4","2026-12-05T01:05:00Z",[NSM,LIFE,IG],
  ["Singapore trains its math teachers about 100 hours a year. How many hours do ours get? 👩🏾‍🏫","Better teachers make better students. That's why every school we work with gets teacher training, not just books.","From our interview on Usaku FM 90.5 in Yola, Nigeria."],"#TeacherTraining #MathEducation #Nigeria"),
 ("NG05","https://media.posty.hu/I6bekj3teR.mp4","2026-12-06T01:05:00Z",[CTC,IG],
  ["Why did the greatest mathematicians all live before 1850? 🤔","Newton, Euler and Gauss learned math by mastery, before school turned it into a race through grades. We teach the way they learned.","From my interview on Usaku FM 90.5 in Yola, Nigeria."],"#CountingToCalculus #MathHistory #Euler"),
 ("NG06","https://media.posty.hu/hV8z00Du2u.mp4","2026-12-07T01:05:00Z",[LIFE,NSM,IG],
  ["\"If you refuse change, change will change you.\" 🚗","Victor Dauda Tarfa on Usaku FM 90.5 in Yola: you don't argue with the horse and carriage. You build the car. The AI age needs a new way to teach math.","We're building it now, for families and schools."],"#FutureOfEducation #AI #Nigeria"),
]
out=[]
for sid,media,date,chans,body,tags in S:
    posts=[]
    for ch in chans:
        lines=body+(NG if ch==NSM else [l.format(link="tinyurl.com/CountingToCalculus" if ch==IG else "https://tinyurl.com/CountingToCalculus") for l in US])+[tags]
        posts.append({"integrationId":ch,"date":date,"type":"draft","shortLink":False,"settings":[{"key":"post_type","value":"post"}],
          "postsAndComments":[{"content":''.join(f"<p>{l}</p>" for l in lines),"attachments":[media]}]})
    out.append({"id":sid,"socialPost":posts})
json.dump(out,open('/tmp/claude-0/-home-user-amosthemathguy-lifestem-academy/b8491276-fe8f-5b12-9a8f-5190752229a3/scratchpad/ng_trip/drafts.json','w'),ensure_ascii=False)
print(json.dumps(out[0]['socialPost'][0],ensure_ascii=False)[:600])
