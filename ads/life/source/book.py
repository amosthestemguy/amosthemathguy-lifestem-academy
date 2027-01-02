import json
D=json.load(open('days.json'));m={o['date']:o for o in D}
a,b=m['2027-01-01'],m['2027-01-29']
A16=json.load(open('media.json'))['LIFE_ad_16s_9x16.mp4'];A36=json.load(open('media.json'))['LIFE_ad_36s_9x16.mp4']
if a['video'].startswith('LIFE_ad_36'):
    a.update(video='LIFE_ad_16s_9x16.mp4',videoUrl=A16,ytTitle='This Is the Time to Take Action #Shorts',videoCaption=b['videoCaption'].replace('#Friendship','#Purpose').replace('What have you been putting off?','A new year is open in front of you. What have you been putting off?'))
    a['ytDescription']=a['videoCaption'].rsplit('\n\n',1)[0]+'\n\nLIFE is the Learning Institute For Excellence: preparing students for life in the age of AI.\nLearn more: https://livingsensibly.org'
    b.update(video='LIFE_ad_36s_9x16.mp4',videoUrl=A36,ytTitle='Live a Life of Excellence',videoCaption='You were made for more than scrolling. 🌅\n\n“How can I make the most of the life that God has blessed me with?”\n\nAsk that question with a friend today. Then each of you choose one thing to do about it this week.\n\nSend this to the friend you want beside you.\n\n#Friendship #LIFE #Students')
    json.dump(D,open('days.json','w'),ensure_ascii=False,indent=1)
FB,IG,YT='cmwv4tf7l01f5mi86y1jeo2qy','cmwv4u4ob01f9mi86xmixlmn4','cmwv4vph701fhmi86bdmhirfd'
h=lambda s:''.join(f'<p>{l}</p>' for l in s.split('\n') if l.strip())
import datetime
nx=lambda d:(datetime.date.fromisoformat(d)+datetime.timedelta(1)).isoformat()
P=[]
for o in D:
    d=o['date'];pt=[{'key':'post_type','value':'post'}]
    def add(i,t,s,c,u,**k): P.append((d,dict(integrationId=i,date=t,type='schedule',shortLink=False,settings=s,postsAndComments=[dict(content=c,attachments=[u],**k)])))
    fc=h(o['flyerCaption'])
    for i in(FB,IG): add(i,d+'T12:00:00.000Z',pt,fc,o['flyerUrl'])
    if 'video' in o:
        vc=h(o['videoCaption'])
        add(FB,d+'T23:30:00.000Z',pt,vc,o['videoUrl'])
        add(IG,(nx(d)+'T00:30:00.000Z') if d[-2:] in('07','08','14','15') else d+'T23:30:00.000Z',pt,vc,o['videoUrl'],cover={'frameSeconds':1.6})
        if d!='2027-01-29': add(YT,d+'T23:30:00.000Z',[{'key':'title','value':o['ytTitle']},{'key':'type','value':'public'},{'key':'selfDeclaredMadeForKids','value':'no'}],h(o['ytDescription']),o['videoUrl'])
json.dump([p for _,p in P],open('payload.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(len(P),max(len(p['settings'][0]['value']) for _,p in P if p['integrationId']==YT))
    import sys
    lo,hi=sys.argv[1:3]
    print(json.dumps([p for d,p in P if lo<=d[-2:]<=hi],ensure_ascii=False,separators=(',',':')))
