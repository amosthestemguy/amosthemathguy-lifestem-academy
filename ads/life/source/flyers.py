W='Why Do I Exist? Living a Life of Purpose';H='Pursuing Excellence in Character';P='Principles for Academic Excellence'
# date, theme, look, quote (*yellow*), book, today's step, extra
F=[
('01-01','Purpose','q','Three questions for 2027',H,'Write one honest sentence under each.',['What will you live for?','How are you moving towards your goal?','How are you spending your time?']),
('01-02','Gifts and learning','k','Please keep going, *keep growing,* keep gaining wisdom.',W,'Name one thing you will learn this month.',None),
('01-03','Rest and reflect','w','Live with *simplicity* remembering that stuff does not satisfy.',W,'Give away one thing you do not need.',None),
('01-04','Purpose','y','Purpose is like gold in this day and age.',W,'Finish this sentence: “I am here to…”',None),
('01-05','Time and habits','24','Both the rich and poor have *twenty‑four hours* in a day.',H,'Draw 24 boxes. Label where each hour went.',None),
('01-06','Wisdom for the age of AI','k','We cannot let technology rule us and *how we think.*',W,'Think for ten minutes before you ask AI.',None),
('01-07','Character','y','Choices have consequences. Think before you act.',H,'Ask first: how does this affect the people around me?',None),
('01-08','Friends and service','bond','Are you a *covalent* friend?',H,'Ask a friend, “What can I help you with?”',None),
('01-09','Gifts and learning','p','Newton read Descartes, and he *remained Newton.*',P,'Learn from someone great. Then do your own work.',('GodfreyKneller-IsaacNewton-1689.jpg','Isaac Newton','1643–1727')),
('01-10','Rest and reflect','w','No matter what we create, it should *never become our Lord.*',W,'Leave your phone in another room for one hour.',None),
('01-11','Purpose','k','A vision *shapes* how you ought to live.',H,'Write down where you want to be in five years.',None),
('01-12','Time and habits','y','You will eventually get better at whatever you are doing.',H,'So choose one good thing to do every day this week.',None),
('01-13','Wisdom for the age of AI','tower','Your mind is like a *control tower,* telling you what to do.',H,'Unfollow one account that does not help you grow.',None),
('01-14','Character','k','Integrity requires *consistency.*',H,'Keep one small promise today, even if nobody is watching.',None),
('01-15','Friends and service','y','Do not leave your city the way you found it.',H,'Fix, clean or report one thing on your street.',None),
('01-16','Gifts and learning','p','He saw a need and he was *willing to step out and help.*',H,'What job at home could you make easier?',('Blaise_Pascal_Versailles.jpg','Blaise Pascal','built a calculating machine as a teenager, to help his father with his tax work')),
('01-17','Rest and reflect','w','We have a *limited amount of time* on earth.',W,'Spend one hour today with someone you love.',None),
('01-18','Character','k','We need to learn to relate to people based on the *content of their heart,* not how they appear.',H,'On Dr. King’s day, learn one new person’s story.',None),
('01-19','Time and habits','week','Time wastage is an *epidemic* today.',W,'Each night, color the hours you used as planned.',None),
('01-20','Wisdom for the age of AI','k','When a muscle is not used often *it gets weak.*',W,'Your mind too. Solve one problem by hand today.',None),
('01-21','Character','y','Learn to stand for the truth even if you will be alone.',H,'Say the true thing today, and say it kindly.',None),
('01-22','Friends and service','k','You should *bring out the best* in the people you meet.',H,'Tell one person exactly what they do well.',None),
('01-23','Gifts and learning','q','Five ways to keep learning',P,'Pick one for this weekend.',['Use your talents','Read good books','Attend seminars','Watch good documentaries','Have productive conversations']),
('01-24','Rest and reflect','w','Let the words you speak *have meaning.*',H,'Send one message of thanks today.',None),
('01-25','Purpose','k','Don’t just live your life for the *here and now* alone.',H,'Plan one thing your older self will thank you for.',None),
('01-26','Time and habits','y','With directions you will go further.',P,'Write tomorrow’s timetable before you sleep.',None),
('01-27','Wisdom for the age of AI','p','If you can’t meet a great intellectual, *get their books and read them.*',P,'Read ten pages of a real book today.',('Euklid2.jpg','Euclid','people have learned from his book for over 2,000 years')),
('01-28','Character','k','Leaders are not perfect, but they are willing to *accept responsibility.*',H,'Own one mistake today, without an excuse.',None),
('01-29','Friends and service','y','You have what it takes to make a difference.',H,'Do one helpful thing before noon.',None),
('01-30','Gifts and learning','a','I want you to aim for the best and *give your best.*',P,'Choose one task today and do it properly.',None),
('01-31','Rest and reflect','w','It is a *privilege and blessing* to learn so don’t waste it.',P,'Thank someone who taught you something.',None),
]
if __name__=='__main__':
    import re,json
    n=lambda s:re.sub(r'\s+',' ',s.replace('‑','-').replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')).lower()
    T={k:n(open('../src/'+f).read()) for k,f in((W,'why.txt'),(H,'char.txt'),(P,'exc.txt'))}
    for d,_,l,q,b,_,x in F:
        for s in ([q] if l not in('q','bond') else (x or []) if d=='01-01' else []):
            t=n(s.replace('*','').strip('…')).rstrip('.')
            if t not in T[b]: print('NOT FOUND',d,t)
    json.dump(F,open('flyers.json','w'));print(len(F))
