"""Rebuilds openstax.js (books, PDFs) and topics.json (worksheet topics). Run: python3 build.py"""
import json,urllib.request,pathlib
here=pathlib.Path(__file__).parent
b=json.load(urllib.request.urlopen('https://openstax.org/apps/cms/api/books/?format=json'))['books']
out={x['slug'].split('/')[-1]:[x['title'].replace('®',''),x.get('high_resolution_pdf_url') or ''] for x in b if x['book_state']=='live'}
(here/'openstax.js').write_text('// Made by build.py from the OpenStax book list: slug, title, free PDF\nconst OPENSTAX='+json.dumps(out,ensure_ascii=False,indent=0)+';\n')
L=json.load(open(here.parent/'toolsformasteringmath/data/extra/index.json'))['lessons']
(here/'topics.json').write_text(json.dumps([{'n':l['n'],'title':l['title'],'skills':l['skills']} for l in L],ensure_ascii=False,indent=0))
print(len(out),'books',sum(len(l['skills'])for l in L),'topics')
