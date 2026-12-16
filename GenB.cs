using System;
class GenB {
  static string t(sbyte v){return "sbyte";}
  static string t(short v){return "short";}
  static string t(char v){return "char";}
  static string t(int v){return "int";}
  static string t(long v){return "long";}
  static string t(float v){return "float";}
  static string t(double v){return "double";}
  static string op00() { sbyte x = (sbyte) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op01() { sbyte x = (sbyte) 0; short y = (short) 0; return t(x + y); }
  static string op02() { sbyte x = (sbyte) 0; char y = (char) 0; return t(x + y); }
  static string op03() { sbyte x = (sbyte) 0; int y = (int) 0; return t(x + y); }
  static string op04() { sbyte x = (sbyte) 0; long y = (long) 0; return t(x + y); }
  static string op05() { sbyte x = (sbyte) 0; float y = (float) 0; return t(x + y); }
  static string op06() { sbyte x = (sbyte) 0; double y = (double) 0; return t(x + y); }
  static string op10() { short x = (short) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op11() { short x = (short) 0; short y = (short) 0; return t(x + y); }
  static string op12() { short x = (short) 0; char y = (char) 0; return t(x + y); }
  static string op13() { short x = (short) 0; int y = (int) 0; return t(x + y); }
  static string op14() { short x = (short) 0; long y = (long) 0; return t(x + y); }
  static string op15() { short x = (short) 0; float y = (float) 0; return t(x + y); }
  static string op16() { short x = (short) 0; double y = (double) 0; return t(x + y); }
  static string op20() { char x = (char) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op21() { char x = (char) 0; short y = (short) 0; return t(x + y); }
  static string op22() { char x = (char) 0; char y = (char) 0; return t(x + y); }
  static string op23() { char x = (char) 0; int y = (int) 0; return t(x + y); }
  static string op24() { char x = (char) 0; long y = (long) 0; return t(x + y); }
  static string op25() { char x = (char) 0; float y = (float) 0; return t(x + y); }
  static string op26() { char x = (char) 0; double y = (double) 0; return t(x + y); }
  static string op30() { int x = (int) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op31() { int x = (int) 0; short y = (short) 0; return t(x + y); }
  static string op32() { int x = (int) 0; char y = (char) 0; return t(x + y); }
  static string op33() { int x = (int) 0; int y = (int) 0; return t(x + y); }
  static string op34() { int x = (int) 0; long y = (long) 0; return t(x + y); }
  static string op35() { int x = (int) 0; float y = (float) 0; return t(x + y); }
  static string op36() { int x = (int) 0; double y = (double) 0; return t(x + y); }
  static string op40() { long x = (long) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op41() { long x = (long) 0; short y = (short) 0; return t(x + y); }
  static string op42() { long x = (long) 0; char y = (char) 0; return t(x + y); }
  static string op43() { long x = (long) 0; int y = (int) 0; return t(x + y); }
  static string op44() { long x = (long) 0; long y = (long) 0; return t(x + y); }
  static string op45() { long x = (long) 0; float y = (float) 0; return t(x + y); }
  static string op46() { long x = (long) 0; double y = (double) 0; return t(x + y); }
  static string op50() { float x = (float) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op51() { float x = (float) 0; short y = (short) 0; return t(x + y); }
  static string op52() { float x = (float) 0; char y = (char) 0; return t(x + y); }
  static string op53() { float x = (float) 0; int y = (int) 0; return t(x + y); }
  static string op54() { float x = (float) 0; long y = (long) 0; return t(x + y); }
  static string op55() { float x = (float) 0; float y = (float) 0; return t(x + y); }
  static string op56() { float x = (float) 0; double y = (double) 0; return t(x + y); }
  static string op60() { double x = (double) 0; sbyte y = (sbyte) 0; return t(x + y); }
  static string op61() { double x = (double) 0; short y = (short) 0; return t(x + y); }
  static string op62() { double x = (double) 0; char y = (char) 0; return t(x + y); }
  static string op63() { double x = (double) 0; int y = (int) 0; return t(x + y); }
  static string op64() { double x = (double) 0; long y = (long) 0; return t(x + y); }
  static string op65() { double x = (double) 0; float y = (float) 0; return t(x + y); }
  static string op66() { double x = (double) 0; double y = (double) 0; return t(x + y); }
  static void loss() {
    int[] iv = {16777216, 16777217, 123456789};
    foreach (int v in iv) { float f = v; int b = (int) f; Console.WriteLine("LOSS:int>float:"+v+":"+b+":"+(b!=v?1:0)); }
    foreach (int v in iv) { double d = v; int b = (int) d; Console.WriteLine("LOSS:int>double:"+v+":"+b+":"+(b!=v?1:0)); }
    long[] lv = {16777217L, 123456789012L, 9007199254740992L, 9007199254740993L};
    foreach (long v in lv) { float f = v; long b = (long) f; Console.WriteLine("LOSS:long>float:"+v+":"+b+":"+(b!=v?1:0)); }
    foreach (long v in lv) { double d = v; long b = (long) d; Console.WriteLine("LOSS:long>double:"+v+":"+b+":"+(b!=v?1:0)); }
  }
  static void fcast() {
    double[] dv = {3.99, -3.99, 300.7, -129.5, 70000.5, 1e10, -1e10, 1e19, -1e19, double.NaN, double.PositiveInfinity, double.NegativeInfinity};
    for (int i = 0; i < dv.Length; i++) { double d = dv[i];
      Console.WriteLine("FCAST:"+i+":int="+(int)d+":long="+(long)d+":short="+(int)(short)d+":byte="+(int)(sbyte)d+":char="+(int)(char)d);
      float f = (float) d; Console.WriteLine("FCASTF:"+i+":int="+(int)f+":long="+(long)f); }
  }
  static void wrap() {
    long[] wv = {127L,128L,255L,256L,-129L,32767L,32768L,65535L,65536L,2147483647L,2147483648L,-2147483649L,4294967296L};
    for (int i = 0; i < wv.Length; i++) { long v = wv[i];
      Console.WriteLine("WRAP:"+i+":byte="+(int)(sbyte)v+":short="+(int)(short)v+":char="+(int)(char)v+":int="+(int)v); }
  }
  static void Main() {
    Console.WriteLine("OP:byte:byte:"+op00());
    Console.WriteLine("OP:byte:short:"+op01());
    Console.WriteLine("OP:byte:char:"+op02());
    Console.WriteLine("OP:byte:int:"+op03());
    Console.WriteLine("OP:byte:long:"+op04());
    Console.WriteLine("OP:byte:float:"+op05());
    Console.WriteLine("OP:byte:double:"+op06());
    Console.WriteLine("OP:short:byte:"+op10());
    Console.WriteLine("OP:short:short:"+op11());
    Console.WriteLine("OP:short:char:"+op12());
    Console.WriteLine("OP:short:int:"+op13());
    Console.WriteLine("OP:short:long:"+op14());
    Console.WriteLine("OP:short:float:"+op15());
    Console.WriteLine("OP:short:double:"+op16());
    Console.WriteLine("OP:char:byte:"+op20());
    Console.WriteLine("OP:char:short:"+op21());
    Console.WriteLine("OP:char:char:"+op22());
    Console.WriteLine("OP:char:int:"+op23());
    Console.WriteLine("OP:char:long:"+op24());
    Console.WriteLine("OP:char:float:"+op25());
    Console.WriteLine("OP:char:double:"+op26());
    Console.WriteLine("OP:int:byte:"+op30());
    Console.WriteLine("OP:int:short:"+op31());
    Console.WriteLine("OP:int:char:"+op32());
    Console.WriteLine("OP:int:int:"+op33());
    Console.WriteLine("OP:int:long:"+op34());
    Console.WriteLine("OP:int:float:"+op35());
    Console.WriteLine("OP:int:double:"+op36());
    Console.WriteLine("OP:long:byte:"+op40());
    Console.WriteLine("OP:long:short:"+op41());
    Console.WriteLine("OP:long:char:"+op42());
    Console.WriteLine("OP:long:int:"+op43());
    Console.WriteLine("OP:long:long:"+op44());
    Console.WriteLine("OP:long:float:"+op45());
    Console.WriteLine("OP:long:double:"+op46());
    Console.WriteLine("OP:float:byte:"+op50());
    Console.WriteLine("OP:float:short:"+op51());
    Console.WriteLine("OP:float:char:"+op52());
    Console.WriteLine("OP:float:int:"+op53());
    Console.WriteLine("OP:float:long:"+op54());
    Console.WriteLine("OP:float:float:"+op55());
    Console.WriteLine("OP:float:double:"+op56());
    Console.WriteLine("OP:double:byte:"+op60());
    Console.WriteLine("OP:double:short:"+op61());
    Console.WriteLine("OP:double:char:"+op62());
    Console.WriteLine("OP:double:int:"+op63());
    Console.WriteLine("OP:double:long:"+op64());
    Console.WriteLine("OP:double:float:"+op65());
    Console.WriteLine("OP:double:double:"+op66());
    loss(); fcast(); wrap();
  }
}
