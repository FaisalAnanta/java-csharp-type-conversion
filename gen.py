import itertools, json
JT=['byte','short','char','int','long','float','double']
CT=['sbyte','short','char','int','long','float','double']   # sbyte = padanan byte Java (8-bit bertanda)
CONSTS=['100','300','-1','70000']

# ---------- Program A: uji kompilasi (error diizinkan) ----------
def build_A():
    cases=[]  # (id, ctx, t1, t2, java_stmt, cs_stmt)
    for i,a in enumerate(JT):
        for j,b in enumerate(JT):
            if i!=j:
                cases.append((f"IMPL:{a}:{b}","IMPL",a,b,f"{a} x = ({a}) 0; {b} y = x;",f"{CT[i]} x = ({CT[i]}) 0; {CT[j]} y = x;"))
    for j,b in enumerate(JT):
        for c in CONSTS:
            cases.append((f"CONST:{c}:{b}","CONST",c,b,f"{b} y = {c};",f"{CT[j]} y = {c};"))
    for i,a in enumerate(JT):
        for j,b in enumerate(JT):
            cases.append((f"COMP:{a}:{b}","COMP",a,b,f"{a} x = ({a}) 0; {b} y = ({b}) 0; x += y;",f"{CT[i]} x = ({CT[i]}) 0; {CT[j]} y = ({CT[j]}) 0; x += y;"))
    for i,a in enumerate(JT):
        cases.append((f"COMPC:{a}","COMPC",a,"1",f"{a} x = ({a}) 0; x += 1;",f"{CT[i]} x = ({CT[i]}) 0; x += 1;"))
    return cases

def write_A():
    cases=build_A()
    jl=["public class GenA {"]; cl=["using System;","class GenA {"]
    jmap={}; cmap={}
    for k,(cid,ctx,a,b,js,cs) in enumerate(cases):
        jl.append(f"  static void m{k}() {{ {js} }}"); jmap[len(jl)]=cid
        cl.append(f"  static void m{k}() {{ {cs} }}"); cmap[len(cl)]=cid
    jl.append("  public static void main(String[] a){}\n}"); cl.append("  static void Main(){}\n}")
    open("GenA.java","w").write("\n".join(jl)+"\n"); open("GenA.cs","w").write("\n".join(cl)+"\n")
    json.dump({"java":jmap,"cs":cmap,"cases":[c[:4] for c in cases]},open("mapA.json","w"))
    return cases

# ---------- Program B: harus kompilasi penuh, dijalankan ----------
def build_B():
    # Java
    j=["public class GenB {"]
    for t in JT: j.append(f"  static String t({t} v){{return \"{t}\";}}")
    ops=[]
    for i,a in enumerate(JT):
        for k,b in enumerate(JT):
            j.append(f"  static String op{i}{k}() {{ {a} x = ({a}) 0; {b} y = ({b}) 0; return t(x + y); }}"); ops.append((i,k))
    j.append("  static void loss() {")
    j.append("    int[] iv = {16777216, 16777217, 123456789};")
    j.append("    for (int v : iv) { float f = v; int b = (int) f; System.out.println(\"LOSS:int>float:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    j.append("    for (int v : iv) { double d = v; int b = (int) d; System.out.println(\"LOSS:int>double:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    j.append("    long[] lv = {16777217L, 123456789012L, 9007199254740992L, 9007199254740993L};")
    j.append("    for (long v : lv) { float f = v; long b = (long) f; System.out.println(\"LOSS:long>float:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    j.append("    for (long v : lv) { double d = v; long b = (long) d; System.out.println(\"LOSS:long>double:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    j.append("  }")
    j.append("  static void fcast() {")
    j.append("    double[] dv = {3.99, -3.99, 300.7, -129.5, 70000.5, 1e10, -1e10, 1e19, -1e19, Double.NaN, Double.POSITIVE_INFINITY, Double.NEGATIVE_INFINITY};")
    j.append("    for (int i = 0; i < dv.length; i++) { double d = dv[i];")
    j.append("      System.out.println(\"FCAST:\"+i+\":int=\"+(int)d+\":long=\"+(long)d+\":short=\"+(int)(short)d+\":byte=\"+(int)(byte)d+\":char=\"+(int)(char)d);")
    j.append("      float f = (float) d; System.out.println(\"FCASTF:\"+i+\":int=\"+(int)f+\":long=\"+(long)f); }")
    j.append("  }")
    j.append("  static void wrap() {")
    j.append("    long[] wv = {127L,128L,255L,256L,-129L,32767L,32768L,65535L,65536L,2147483647L,2147483648L,-2147483649L,4294967296L};")
    j.append("    for (int i = 0; i < wv.length; i++) { long v = wv[i];")
    j.append("      System.out.println(\"WRAP:\"+i+\":byte=\"+(int)(byte)v+\":short=\"+(int)(short)v+\":char=\"+(int)(char)v+\":int=\"+(int)v); }")
    j.append("  }")
    j.append("  public static void main(String[] a) {")
    for i,k in ops: j.append(f"    System.out.println(\"OP:{JT[i]}:{JT[k]}:\"+op{i}{k}());")
    j.append("    loss(); fcast(); wrap();")
    j.append("  }\n}")
    open("GenB.java","w").write("\n".join(j)+"\n")
    # C#
    c=["using System;","class GenB {"]
    for t in CT: c.append(f"  static string t({t} v){{return \"{t}\";}}")
    for i,a in enumerate(CT):
        for k,b in enumerate(CT):
            c.append(f"  static string op{i}{k}() {{ {a} x = ({a}) 0; {b} y = ({b}) 0; return t(x + y); }}")
    c.append("  static void loss() {")
    c.append("    int[] iv = {16777216, 16777217, 123456789};")
    c.append("    foreach (int v in iv) { float f = v; int b = (int) f; Console.WriteLine(\"LOSS:int>float:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    c.append("    foreach (int v in iv) { double d = v; int b = (int) d; Console.WriteLine(\"LOSS:int>double:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    c.append("    long[] lv = {16777217L, 123456789012L, 9007199254740992L, 9007199254740993L};")
    c.append("    foreach (long v in lv) { float f = v; long b = (long) f; Console.WriteLine(\"LOSS:long>float:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    c.append("    foreach (long v in lv) { double d = v; long b = (long) d; Console.WriteLine(\"LOSS:long>double:\"+v+\":\"+b+\":\"+(b!=v?1:0)); }")
    c.append("  }")
    c.append("  static void fcast() {")
    c.append("    double[] dv = {3.99, -3.99, 300.7, -129.5, 70000.5, 1e10, -1e10, 1e19, -1e19, double.NaN, double.PositiveInfinity, double.NegativeInfinity};")
    c.append("    for (int i = 0; i < dv.Length; i++) { double d = dv[i];")
    c.append("      Console.WriteLine(\"FCAST:\"+i+\":int=\"+(int)d+\":long=\"+(long)d+\":short=\"+(int)(short)d+\":byte=\"+(int)(sbyte)d+\":char=\"+(int)(char)d);")
    c.append("      float f = (float) d; Console.WriteLine(\"FCASTF:\"+i+\":int=\"+(int)f+\":long=\"+(long)f); }")
    c.append("  }")
    c.append("  static void wrap() {")
    c.append("    long[] wv = {127L,128L,255L,256L,-129L,32767L,32768L,65535L,65536L,2147483647L,2147483648L,-2147483649L,4294967296L};")
    c.append("    for (int i = 0; i < wv.Length; i++) { long v = wv[i];")
    c.append("      Console.WriteLine(\"WRAP:\"+i+\":byte=\"+(int)(sbyte)v+\":short=\"+(int)(short)v+\":char=\"+(int)(char)v+\":int=\"+(int)v); }")
    c.append("  }")
    c.append("  static void Main() {")
    for i,k in ops: c.append(f"    Console.WriteLine(\"OP:{JT[i]}:{JT[k]}:\"+op{i}{k}());")
    c.append("    loss(); fcast(); wrap();")
    c.append("  }\n}")
    open("GenB.cs","w").write("\n".join(c)+"\n")

write_A(); build_B()
print("ok", len(build_A()))
