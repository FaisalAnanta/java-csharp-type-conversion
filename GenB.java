public class GenB {
  static String t(byte v){return "byte";}
  static String t(short v){return "short";}
  static String t(char v){return "char";}
  static String t(int v){return "int";}
  static String t(long v){return "long";}
  static String t(float v){return "float";}
  static String t(double v){return "double";}
  static String op00() { byte x = (byte) 0; byte y = (byte) 0; return t(x + y); }
  static String op01() { byte x = (byte) 0; short y = (short) 0; return t(x + y); }
  static String op02() { byte x = (byte) 0; char y = (char) 0; return t(x + y); }
  static String op03() { byte x = (byte) 0; int y = (int) 0; return t(x + y); }
  static String op04() { byte x = (byte) 0; long y = (long) 0; return t(x + y); }
  static String op05() { byte x = (byte) 0; float y = (float) 0; return t(x + y); }
  static String op06() { byte x = (byte) 0; double y = (double) 0; return t(x + y); }
  static String op10() { short x = (short) 0; byte y = (byte) 0; return t(x + y); }
  static String op11() { short x = (short) 0; short y = (short) 0; return t(x + y); }
  static String op12() { short x = (short) 0; char y = (char) 0; return t(x + y); }
  static String op13() { short x = (short) 0; int y = (int) 0; return t(x + y); }
  static String op14() { short x = (short) 0; long y = (long) 0; return t(x + y); }
  static String op15() { short x = (short) 0; float y = (float) 0; return t(x + y); }
  static String op16() { short x = (short) 0; double y = (double) 0; return t(x + y); }
  static String op20() { char x = (char) 0; byte y = (byte) 0; return t(x + y); }
  static String op21() { char x = (char) 0; short y = (short) 0; return t(x + y); }
  static String op22() { char x = (char) 0; char y = (char) 0; return t(x + y); }
  static String op23() { char x = (char) 0; int y = (int) 0; return t(x + y); }
  static String op24() { char x = (char) 0; long y = (long) 0; return t(x + y); }
  static String op25() { char x = (char) 0; float y = (float) 0; return t(x + y); }
  static String op26() { char x = (char) 0; double y = (double) 0; return t(x + y); }
  static String op30() { int x = (int) 0; byte y = (byte) 0; return t(x + y); }
  static String op31() { int x = (int) 0; short y = (short) 0; return t(x + y); }
  static String op32() { int x = (int) 0; char y = (char) 0; return t(x + y); }
  static String op33() { int x = (int) 0; int y = (int) 0; return t(x + y); }
  static String op34() { int x = (int) 0; long y = (long) 0; return t(x + y); }
  static String op35() { int x = (int) 0; float y = (float) 0; return t(x + y); }
  static String op36() { int x = (int) 0; double y = (double) 0; return t(x + y); }
  static String op40() { long x = (long) 0; byte y = (byte) 0; return t(x + y); }
  static String op41() { long x = (long) 0; short y = (short) 0; return t(x + y); }
  static String op42() { long x = (long) 0; char y = (char) 0; return t(x + y); }
  static String op43() { long x = (long) 0; int y = (int) 0; return t(x + y); }
  static String op44() { long x = (long) 0; long y = (long) 0; return t(x + y); }
  static String op45() { long x = (long) 0; float y = (float) 0; return t(x + y); }
  static String op46() { long x = (long) 0; double y = (double) 0; return t(x + y); }
  static String op50() { float x = (float) 0; byte y = (byte) 0; return t(x + y); }
  static String op51() { float x = (float) 0; short y = (short) 0; return t(x + y); }
  static String op52() { float x = (float) 0; char y = (char) 0; return t(x + y); }
  static String op53() { float x = (float) 0; int y = (int) 0; return t(x + y); }
  static String op54() { float x = (float) 0; long y = (long) 0; return t(x + y); }
  static String op55() { float x = (float) 0; float y = (float) 0; return t(x + y); }
  static String op56() { float x = (float) 0; double y = (double) 0; return t(x + y); }
  static String op60() { double x = (double) 0; byte y = (byte) 0; return t(x + y); }
  static String op61() { double x = (double) 0; short y = (short) 0; return t(x + y); }
  static String op62() { double x = (double) 0; char y = (char) 0; return t(x + y); }
  static String op63() { double x = (double) 0; int y = (int) 0; return t(x + y); }
  static String op64() { double x = (double) 0; long y = (long) 0; return t(x + y); }
  static String op65() { double x = (double) 0; float y = (float) 0; return t(x + y); }
  static String op66() { double x = (double) 0; double y = (double) 0; return t(x + y); }
  static void loss() {
    int[] iv = {16777216, 16777217, 123456789};
    for (int v : iv) { float f = v; int b = (int) f; System.out.println("LOSS:int>float:"+v+":"+b+":"+(b!=v?1:0)); }
    for (int v : iv) { double d = v; int b = (int) d; System.out.println("LOSS:int>double:"+v+":"+b+":"+(b!=v?1:0)); }
    long[] lv = {16777217L, 123456789012L, 9007199254740992L, 9007199254740993L};
    for (long v : lv) { float f = v; long b = (long) f; System.out.println("LOSS:long>float:"+v+":"+b+":"+(b!=v?1:0)); }
    for (long v : lv) { double d = v; long b = (long) d; System.out.println("LOSS:long>double:"+v+":"+b+":"+(b!=v?1:0)); }
  }
  static void fcast() {
    double[] dv = {3.99, -3.99, 300.7, -129.5, 70000.5, 1e10, -1e10, 1e19, -1e19, Double.NaN, Double.POSITIVE_INFINITY, Double.NEGATIVE_INFINITY};
    for (int i = 0; i < dv.length; i++) { double d = dv[i];
      System.out.println("FCAST:"+i+":int="+(int)d+":long="+(long)d+":short="+(int)(short)d+":byte="+(int)(byte)d+":char="+(int)(char)d);
      float f = (float) d; System.out.println("FCASTF:"+i+":int="+(int)f+":long="+(long)f); }
  }
  static void wrap() {
    long[] wv = {127L,128L,255L,256L,-129L,32767L,32768L,65535L,65536L,2147483647L,2147483648L,-2147483649L,4294967296L};
    for (int i = 0; i < wv.length; i++) { long v = wv[i];
      System.out.println("WRAP:"+i+":byte="+(int)(byte)v+":short="+(int)(short)v+":char="+(int)(char)v+":int="+(int)v); }
  }
  public static void main(String[] a) {
    System.out.println("OP:byte:byte:"+op00());
    System.out.println("OP:byte:short:"+op01());
    System.out.println("OP:byte:char:"+op02());
    System.out.println("OP:byte:int:"+op03());
    System.out.println("OP:byte:long:"+op04());
    System.out.println("OP:byte:float:"+op05());
    System.out.println("OP:byte:double:"+op06());
    System.out.println("OP:short:byte:"+op10());
    System.out.println("OP:short:short:"+op11());
    System.out.println("OP:short:char:"+op12());
    System.out.println("OP:short:int:"+op13());
    System.out.println("OP:short:long:"+op14());
    System.out.println("OP:short:float:"+op15());
    System.out.println("OP:short:double:"+op16());
    System.out.println("OP:char:byte:"+op20());
    System.out.println("OP:char:short:"+op21());
    System.out.println("OP:char:char:"+op22());
    System.out.println("OP:char:int:"+op23());
    System.out.println("OP:char:long:"+op24());
    System.out.println("OP:char:float:"+op25());
    System.out.println("OP:char:double:"+op26());
    System.out.println("OP:int:byte:"+op30());
    System.out.println("OP:int:short:"+op31());
    System.out.println("OP:int:char:"+op32());
    System.out.println("OP:int:int:"+op33());
    System.out.println("OP:int:long:"+op34());
    System.out.println("OP:int:float:"+op35());
    System.out.println("OP:int:double:"+op36());
    System.out.println("OP:long:byte:"+op40());
    System.out.println("OP:long:short:"+op41());
    System.out.println("OP:long:char:"+op42());
    System.out.println("OP:long:int:"+op43());
    System.out.println("OP:long:long:"+op44());
    System.out.println("OP:long:float:"+op45());
    System.out.println("OP:long:double:"+op46());
    System.out.println("OP:float:byte:"+op50());
    System.out.println("OP:float:short:"+op51());
    System.out.println("OP:float:char:"+op52());
    System.out.println("OP:float:int:"+op53());
    System.out.println("OP:float:long:"+op54());
    System.out.println("OP:float:float:"+op55());
    System.out.println("OP:float:double:"+op56());
    System.out.println("OP:double:byte:"+op60());
    System.out.println("OP:double:short:"+op61());
    System.out.println("OP:double:char:"+op62());
    System.out.println("OP:double:int:"+op63());
    System.out.println("OP:double:long:"+op64());
    System.out.println("OP:double:float:"+op65());
    System.out.println("OP:double:double:"+op66());
    loss(); fcast(); wrap();
  }
}
