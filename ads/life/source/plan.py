from flyers import F
from clips import C
T={'Purpose':'#Purpose','Time and habits':'#TimeManagement','Wisdom for the age of AI':'#AgeOfAI','Character':'#Character','Friends and service':'#Friendship','Gifts and learning':'#KeepLearning','Rest and reflect':'#Reflect'}
# flyer captions
FC={
'01-01':"Happy New Year! 🎆 Before the goals and the gym plans, answer three questions.\n\nWhat will you live for?\nHow are you moving towards your goal?\nHow are you spending your time?\n\nWrite one honest sentence under each. Keep the page. Read it again on December 31.\n\nWhich of the three is hardest for you?",
'01-02':"You do not have to be great in January. You have to keep growing. 🌱\n\nName one thing you will learn this month. One. Then tell somebody, so they can ask you about it.\n\nWhat will it be?",
'01-03':"Think of the best day you had last year. Was it about a thing, or about people? 🤍\n\nToday, give away one thing you do not need. Somebody else may be praying for it.",
'01-04':"Gold is worth a lot because it is hard to find. So is purpose. ✨\n\nHere is a place to start digging. Finish this sentence in your notebook: “I am here to…”\n\nDo not worry about getting it perfect. Write the first honest answer.\n\nWant to go deeper? Message us the word PURPOSE and we will tell you about Amos’s book, Why Do I Exist?",
'01-05':"24 hours. Nobody gets 25. ⏰\n\nTake out 8 for sleep, 3 for meals and 6 for school. Seven are left. Where did yours go yesterday?\n\nDraw 24 boxes and label them. It takes three minutes and it may surprise you.",
'01-06':"AI can write the answer. It cannot do your growing for you. 🧠\n\nTry this today: think for ten minutes before you ask AI. Write down your own idea first. Then use the tool to test it.\n\nWhat do you think about for yourself?",
'01-07':"Every choice has a “then what?” 🤔\n\nBefore you post it, say it or skip it, stop for five seconds. Ask: how does this affect the people around me?\n\nFive seconds can save you five months.",
'01-08':"Chemistry can teach you about friendship. 🧪\n\nIn an ionic bond, one atom gives and the other takes. In a covalent bond, both share.\n\nWhich kind of friend are you? Ask a friend today, “What can I help you with?”\n\nTag a covalent friend.",
'01-09':"Isaac Newton learned from Descartes. He did not become a copy of Descartes. 🍎\n\nRead great people. Learn from great people. Then do the work that you were made to do.\n\nWho are you learning from right now?",
'01-10':"We made phones. Phones should not run us. 📵\n\nToday, leave your phone in another room for one hour. Talk, walk, read, pray or sit still.\n\nHow long did an hour feel?",
'01-11':"It is hard to walk straight when you do not know where you are going. 🧭\n\nWrite down where you want to be in five years. Then ask: what would that person do today?\n\nTell us one word from your vision.",
'01-12':"Practice complaining and you will get good at it. Practice serving and you will get good at that too. 🎾\n\nYou will get better at whatever you keep doing. So choose carefully.\n\nWhat one good thing will you do every day this week?",
'01-13':"A control tower does not let every plane land. 🛬\n\nYour mind is the same. What you watch, read and follow all ask for permission to land.\n\nUnfollow one account today that does not help you grow. Then follow one that does.",
'01-14':"Integrity is what you do on a normal Thursday when nobody is looking. 🧱\n\nMake one small promise today and keep it. Then do it again tomorrow. That is how trust is built.",
'01-15':"You do not need a title to make your street better. 🧹\n\nFix one thing. Clean one thing. Or report one thing that is broken.\n\nWhat is one problem in your town you wish somebody would solve? It might be you.",
'01-16':"A teenager in France watched his father do long tax sums by hand. So he set out to build a machine that could add. 🔢\n\nHis name was Blaise Pascal. He started around 1642.\n\nHe did not start with “How do I get famous?” He saw a need at home.\n\nWhat job at home could you make easier?",
'01-17':"Time is a gift we cannot save for later. 🕊️\n\nSpend one hour today with someone you love. No screens. Ask them for a story you have never heard.",
'01-18':"Today many of us remember Dr. Martin Luther King Jr. ✊🏾\n\nHe asked us to look at character. That starts with getting to know people.\n\nLearn one new person’s story today. Ask, listen, and do not rush.",
'01-19':"Be your own coach this week. 🟨\n\nPlan your day in blocks. Each night, color in the blocks you used as planned. By Sunday you will see the truth about your week in one look.\n\nNo shame. Just information. Then plan next week better.",
'01-20':"If you never lift anything, your arms get weak. Your mind works the same way. 💪\n\nSolve one problem by hand today. No calculator. No AI. Just you and a pencil.\n\nComment DONE when you finish.",
'01-21':"It is easy to be brave in a crowd that agrees with you. 🗣️\n\nIt takes more to say what is true when you are the only one. You can do it, and you can do it kindly.\n\nWho showed you what courage looks like?",
'01-22':"Some people walk into a room and everybody stands a little taller. Be that person. 🌟\n\nTell one person today exactly what they do well. Not “you’re great.” Tell them the real thing you saw.",
'01-23':"School is one place to learn. It is not the only place. 📚\n\nPick one for this weekend: use a talent, read a good book, attend a seminar, watch a good documentary, or have a real conversation.\n\nWhich one are you choosing?",
'01-24':"Words can be cheap. Yours do not have to be. 💬\n\nSend one message of thanks today. Say what the person did and why it mattered.",
'01-25':"What will your older self thank you for? 🌳\n\nSaving a little. Reading a lot. Learning a skill. Being kind to your family.\n\nPlan one of those things today.\n\nWant to think more about why you are here? Message us the word PURPOSE.",
'01-26':"You would not drive to a new city without directions. Do not walk into tomorrow without them either. 🗺️\n\nWrite tomorrow’s timetable tonight. Five lines is enough.",
'01-27':"You can still learn from Euclid today. His book has taught people for more than 2,000 years. 📖\n\nA book lets you sit with a great mind for the price of your time.\n\nRead ten pages of a real book today. What are you reading?",
'01-28':"“I was wrong. I am sorry. I will fix it.” 🤝\n\nThat is what a leader sounds like.\n\nIf there is one mistake to own today, own it without an excuse. People trust you more, not less.",
'01-29':"You do not have to wait until you are older, richer or famous. 🙌\n\nDo one helpful thing before noon today. Carry something. Teach something. Clean something.\n\nTell us what you did, so somebody else can copy you.",
'01-30':"Giving your best is a habit. It starts with one task. 🏅\n\nChoose one thing today and do it properly from start to finish. Then look at it and be thankful.\n\nWhat did you choose?",
'01-31':"Somebody taught you to read this. 💛\n\nThank a teacher, a parent, an aunt or an older friend today. Tell them one thing you still use.\n\nThat is January! Tomorrow we keep going.",
}
# date -> (clip, YouTube title, caption)
V={
'01-01':('LIFE_ad_36s','Live a Life of Excellence','How do you want to live in 2027? 🌅\n\n“I think we can start a revolution for your generation.”\n\nYou have tools, talents and abilities. You have today. This year, let us help you use them well.\n\nFollow LIFE for one flyer and one short video of encouragement each day, and tag a young person who needs to hear this.'),
'01-02':('15','Say This When You Don’t Understand','What do you say to yourself when you do not understand? 🧩\n\nTry this one: “I will get this. I will find the pattern and I will get it.”\n\nSay it out loud before your next hard page. Then try one more time.\n\nWho needs this before school starts again?'),
'01-04':('01','How Do You Want to Live?','We get so busy that we forget to stop and ask. ⏸️\n\n“How am I going to invent things that can make life better for other people?”\n\nPause for one minute today. Write your answer to one question: in what way do I want to make an impact?'),
'01-05':('02','Give Every Hour a Job','Money disappears when you do not budget it. So does time. ⏳\n\n“Every hour of your day should go somewhere.”\n\nTonight, write down where tomorrow’s hours will go. Start with just three.'),
'01-06':('20','One AI Question to Ask Every Week','AI changes every week. You do not have to chase all of it. 🤖\n\nAsk one question: “What happened in AI this week that I need to be aware of?” Then keep only what helps your goals.\n\nPick a day. Put ten minutes in your calendar. Which day is yours?'),
'01-07':('14','Nobody Gets Good Overnight','They laughed when he tried to dribble. 🏀 So he decided to learn.\n\n“Mathematicians don’t just become the best overnight. It takes a process.”\n\nWhat did you find hard at first that you can do now?'),
'01-08':('08','Do Your Friends Make You Better?','A follower is not the same as a friend. 👥\n\n“Your friends are encouraging you to be better every day, just like you are encouraging them to be better every day.”\n\nSend this to a friend who makes you better. Tell them how.'),
'01-09':('05','Learning Has No Off-Season','Who said learning stops when school stops? ☀️\n\n“The essence of education should be to improve or help us grow and flourish.”\n\nChoose one thing to learn that nobody will grade you on. What is it?'),
'01-11':('23','You Only Get One Life','One life. No practice round. 🕯️\n\n“We only have so much time on this earth.”\n\nEuler gave his best and served his generation. What is one way you can serve yours this week?'),
'01-12':('03','You Only Have 24 Hours','“I only have 24 hours in my day.” So where did they go? 🕒\n\nTonight, look back at today. Account for ten of your hours. You may find time you did not know you had.\n\nWhat was your biggest surprise?'),
'01-13':('18','Be a Thinker and a Builder','Everybody can look things up now. So what makes you stand out? 🔨\n\n“It’s what have you built.”\n\nBuild one small thing this week: a model, a story, a meal, a program, a garden bed. Show us!'),
'01-14':('13','A Test Score Is Not the End','A test can tell you what to work on. It cannot tell you who you are. 📝\n\n“Never allow a system to tell you you’re incapable.”\n\nGot a low mark? Find the one topic that hurt you most. Practice it for ten minutes a day this week.'),
'01-15':('06','What Have You Been Given?','You have something in your hands already. 🎻\n\n“How can I make the most of the life that God has blessed me with?”\n\nName one gift you have. Then name one person you can serve with it this week.'),
'01-16':('21','Why You Should Study More Than One Subject','Math, science, history and philosophy are not enemies. They are neighbors. 🔗\n\n“They need to learn all of the above.”\n\nThis weekend, take your favorite subject and find out who discovered one of its big ideas. Who did you find?'),
'01-18':('22','Smart and Kind','Smart is not enough. 💛\n\n“I think it’s not enough that he was smart. I love that he was kind.”\n\nAmos is talking about Leonhard Euler, one of the greatest mathematicians who ever lived.\n\nWho do you know who is both smart and kind? Tag them.'),
'01-19':('04','Score Your Own Week','Green: I did it. Red: I did not. 🟩🟥\n\n“What can I do to make sure that I can do them next time?”\n\nTry it for seven days with your own plan. A sheet of paper works fine. Are you in?'),
'01-20':('19','Learn How to Learn','The old way of learning will not be enough for the world ahead. 📡\n\n“We have to learn how to learn.”\n\nTry this: read one page, close the book, and explain it out loud to someone. If you get stuck, you have found what to study next.'),
'01-21':('07','What Would Destroy Your Generation?','It is not a disease. It is not caring. 🔥\n\n“I think we can start a revolution for your generation.”\n\nCaring starts small. Choose one thing you stopped caring about and give it 15 minutes today.'),
'01-22':('11','What Is Taking Your Time?','What pulled you away today, and did you even notice? 📲\n\n“Too many distractions that can take away our time without us realizing.”\n\nCheck your screen time together with a friend. Choose one app to rest from this weekend.'),
'01-23':('12','Leave Some Space in Your Day','Being busy every minute is not wisdom. 🍃\n\n“If you are wise you can also give yourself space.”\n\nPut one free half hour in tomorrow’s plan. Nothing fixed. What will you do with it?'),
'01-25':('24','How Will You Serve Your Generation?','“What will we do with the life that we’ve been given?” 🌍\n\nEuler used mathematics to serve people. You may use cooking, coding, music, medicine or a good listening ear.\n\nHow will you serve your generation?'),
'01-26':('10','Make the Most of Your Time','You cannot get yesterday back. You can use today. 🌄\n\n“We need to make the most of the time that we live in.”\n\nChoose the one thing that matters most today and do it first.'),
'01-27':('17','What Will You Do With What You Know?','AI can get an A too. So what is the new gold standard? 🥇\n\n“What am I doing with the knowledge I have acquired?”\n\nTake one thing you learned this month and use it to help one person. Tell us what you did.'),
'01-28':('09','Rest Is Good. Too Much Is Not.','Rest is good for you. Living for the next show is not. 🎮\n\n“If we are all just playing all the time, we’re gonna have a problem.”\n\nChoose your play on purpose. Do the work first, then enjoy the rest.'),
'01-29':('LIFE_ad_16s','This Is the Time to Take Action','“This is not the time to sleep. This is the time to take action.” ⚡\n\nWhat have you been putting off? Do the first five minutes of it now.\n\nThen send this to a friend and start together.'),
'01-30':('16','This Is Not the Time to Sleep','The next few years matter. 🚀\n\n“It is the time to apply yourself to excellence in education.”\n\nOne month done, eleven to go. What will you do well in February?'),
}
import datetime
DAYS=[];name={c[0][:2]:c[0] for c in C}
for d,th,look,q,bk,st,x in F:
    dt=datetime.date(2027,1,int(d[3:]));v=V.get(d)
    o=dict(date=f'2027-{d}',day=dt.strftime('%A'),theme=th,flyer=f'2027-{d}.png',quote=q.replace('*',''),book=bk,flyerCaption=FC[d]+f'\n\n{T[th]} #LIFE #Students')
    if v: o.update(video=name.get(v[0],v[0]+'_9x16')+'.mp4',ytTitle=v[1]+' #Shorts',videoCaption=v[2]+f'\n\n{T[th]} #LIFE #Students',ytDescription=v[2]+'\n\nLIFE is the Learning Institute For Excellence: preparing students for life in the age of AI.\nLearn more: https://livingsensibly.org')
    DAYS.append(o)
if __name__=='__main__':
    import json,re,glob
    n=lambda s:re.sub(r"[^a-z0-9' ]",'',s.replace('’',"'").replace('-',' ').lower())
    tx={}
    for c in C: tx[c[0]]=re.sub(r' +',' ',n(open(f'../cards/{c[0]}.txt').read()))
    ad=re.sub(r' +',' ',n(' '.join(open(f'../work/LIFE_ad_36s_9x16.txt').read().split()) if glob.glob('../work/LIFE_ad_36s_9x16.txt') else ''))
    used=set()
    for o in DAYS:
        if 'video' not in o: assert o['day']=='Sunday';continue
        k=o['video'][:-4];used.add(k)
        for q in re.findall('“(.*?)”',o['videoCaption']):
            t=re.sub(r' +',' ',n(q)).strip()
            if k in tx and t not in tx[k]: print('QUOTE?',o['date'],k,q)
        for s in (o['flyerCaption'],o['videoCaption']): assert not re.search(r'https?:|www|\.org|@|\$',s),s
    print(len(DAYS),len(used),set(tx)-used);json.dump(DAYS,open('days.json','w'),ensure_ascii=False,indent=1)
