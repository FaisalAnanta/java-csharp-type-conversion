import subprocess, re, json, glob, os
CSC=glob.glob("/home/icalzzz/.dotnet/sdk/*/Roslyn/bincore/csc.dll")[0]
REF=glob.glob("/home/icalzzz/.dotnet/packs/Microsoft.NETCore.App.Ref/*/ref/net8.0")[0]
RT=glob.glob("/home/icalzzz/.dotnet/shared/Microsoft.NETCore.App/*")[0].split("/")[-1]
refs=[f"-r:{p}" for p in glob.glob(REF+"/*.dll")]
env=dict(os.environ,DOTNET_CLI_TELEMETRY_OPTOUT="1",DOTNET_NOLOGO="1")
def csc(src,out):
    return subprocess.run(["dotnet",CSC,"-nologo","-nowarn:CS0219,CS0168",f"-out:{out}","-target:exe",src]+refs,capture_output=True,text=True,env=env)
open("GenA.runtimeconfig.json","w").write('{"runtimeOptions":{"tfm":"net8.0","framework":{"name":"Microsoft.NETCore.App","version":"%s"}}}'%RT)
shutil=__import__("shutil"); shutil.copy("GenA.runtimeconfig.json","GenB.runtimeconfig.json")
m=json.load(open("mapA.json")); jmap={int(k):v for k,v in m["java"].items()}; cmap={int(k):v for k,v in m["cs"].items()}
# --- A: Java
p=subprocess.run(["javac","-Xmaxerrs","1000","GenA.java"],capture_output=True,text=True)
jerr={}
for mm in re.finditer(r"GenA\.java:(\d+): error: (.*)",p.stderr):
    ln=int(mm.group(1)); jerr.setdefault(jmap[ln],mm.group(2))
# --- A: C#
p=csc("GenA.cs","GenA.dll"); cerr={}
for mm in re.finditer(r"GenA\.cs\((\d+),\d+\): error (CS\d+): ([^\r\n]*)",p.stdout+p.stderr):
    ln=int(mm.group(1)); cerr.setdefault(cmap[ln],f"{mm.group(2)}")
# --- B
pj=subprocess.run(["javac","GenB.java"],capture_output=True,text=True); print("javac B rc",pj.returncode,pj.stderr[:300])
rj=subprocess.run(["java","GenB"],capture_output=True,text=True)
pc=csc("GenB.cs","GenB.dll"); print("csc B rc",pc.returncode,(pc.stdout+pc.stderr)[:300])
rc=subprocess.run(["dotnet","GenB.dll"],capture_output=True,text=True,env=env)
json.dump({"jerr":jerr,"cerr":cerr,"jout":rj.stdout.splitlines(),"cout":rc.stdout.splitlines(),"cases":m["cases"]},open("results.json","w"),indent=1)
print(len(jerr),"java errors;",len(cerr),"c# errors;",len(rj.stdout.splitlines()),len(rc.stdout.splitlines()),"output lines")
