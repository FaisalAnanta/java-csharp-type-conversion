import json
R=json.load(open("results.json")); je,ce=R["jerr"],R["cerr"]
JT=['byte','short','char','int','long','float','double']
# ORACLE implisit (JLS 5.1.2 dan ECMA-334 numeric conversions, dibatasi 7 tipe)
WID={'byte':{'short','int','long','float','double'},'short':{'int','long','float','double'},
     'char':{'int','long','float','double'},'int':{'long','float','double'},
     'long':{'float','double'},'float':{'double'},'double':set()}
rng={'byte':(-128,127),'short':(-32768,32767),'char':(0,65535)}
def jacc(cid): return cid not in je
def cacc(cid): return cid not in ce
out={}
# IMPL
n=0;mj=0;mc=0;diff=[]
for a in JT:
    for b in JT:
        if a==b: continue
        cid=f"IMPL:{a}:{b}"; exp=b in WID[a]; n+=1
        mj+= (jacc(cid)==exp); mc+= (cacc(cid)==exp)
        if jacc(cid)!=cacc(cid): diff.append(cid)
print(f"IMPL pasangan={n} cocok-oracle Java={mj} C#={mc} beda-antar-bahasa={diff}")
print("  diterima:", sum(jacc(f'IMPL:{a}:{b}') for a in JT for b in JT if a!=b), "ditolak:", sum(not jacc(f'IMPL:{a}:{b}') for a in JT for b in JT if a!=b))
# CONST
print("\nCONST (kons : target -> Java / C#)")
n=0;mj=0;mc=0;cd=[]
for c in ['100','300','-1','70000']:
    row=[]
    for b in JT:
        cid=f"CONST:{c}:{b}"; v=int(c)
        expJ = (b in ('int','long','float','double')) or (rng[b][0]<=v<=rng[b][1])
        expC = (b in ('int','long','float','double')) or (b!='char' and rng[b][0]<=v<=rng[b][1])
        n+=1; mj+=(jacc(cid)==expJ); mc+=(cacc(cid)==expC)
        if jacc(cid)!=cacc(cid): cd.append(cid)
        row.append(f"{b}:{'A' if jacc(cid) else 'R'}/{'A' if cacc(cid) else 'R'}")
    print(" ",c,row)
print(f"  n={n} cocok-oracle Java={mj} C#={mc} beda-antar-bahasa={len(cd)} {cd}")
# COMP
print("\nCOMP (x += y), Java diterima:", sum(jacc(f'COMP:{a}:{b}') for a in JT for b in JT), "/49 ; C# diterima:", sum(cacc(f'COMP:{a}:{b}') for a in JT for b in JT),"/49")
mc=0; mism=[]
for a in JT:
    for b in JT:
        cid=f"COMP:{a}:{b}"
        # prediksi spesifikasi C#: y harus konversi implisit ke tipe x (atau identitas)
        exp = (a==b) or (b in WID[b] if False else (a in WID[b]))
        # y bertipe b -> x bertipe a: implisit jika a ada di WID[b]
        exp = (a==b) or (a in WID[b])
        mc+=(cacc(cid)==exp)
        if cacc(cid)!=exp: mism.append((cid,cacc(cid),exp))
print("  cocok prediksi aturan spesifikasi C#:",mc,"/49; tidak cocok:",mism)
print("  Java ditolak:",[k for k in je if k.startswith("COMP:")])
print("  COMPC Java/C#:",[(a,jacc(f'COMPC:{a}'),cacc(f'COMPC:{a}')) for a in JT])
# nilai
jo,co=R["jout"],R["cout"]
print("\nOUTPUT sama:",jo==co, " baris:",len(jo))
dif=[(i,x,y) for i,(x,y) in enumerate(zip(jo,co)) if x!=y]
print("baris berbeda:",len(dif))
for i,x,y in dif: print("  J:",x,"\n  C:",y)
ops=[l for l in jo if l.startswith("OP:")]
from collections import Counter
print("OP tipe hasil (Java):",Counter(l.split(":")[3] for l in ops))
print("LOSS:"); [print(" ",l) for l in jo if l.startswith("LOSS")]
json.dump({"diff":dif},open("diff.json","w"))
