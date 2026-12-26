import csv,sys
genres=set(open('genres.txt',encoding='utf-8').read().split())
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8')))
assert rows[0]==["ジャンル","問題","正解","誤答1","誤答2","誤答3"],"header"
bad=0;seen=set();per={}
for i,r in enumerate(rows[1:],2):
    ok=len(r)==6 and r[0] in genres and all(x.strip() for x in r) and len(set(r[2:]))==4 and r[1] not in seen
    if not ok: print("BAD line",i,r);bad+=1;continue
    seen.add(r[1]);per[r[0]]=per.get(r[0],0)+1
print(len(rows)-1,"questions",len(per),"genres",bad,"bad")
sys.exit(1 if bad or len(rows)<2 else 0)
