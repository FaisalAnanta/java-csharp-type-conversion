Paket replikasi: Analisis konversi tipe Java vs C#
Lingkungan saat eksperimen: OpenJDK 21 (javac 21.0.12.1), .NET SDK 8.0.131 (runtime 8.0.31), Ubuntu 24.04 x86-64.

Langkah:
1. python3 gen.py      -> membuat GenA.java/GenA.cs (uji kompilasi) dan GenB.java/GenB.cs (uji run-time)
2. python3 run.py      -> mengompilasi dan menjalankan semuanya, menulis results.json
3. python3 analyze.py  -> membandingkan hasil dengan oracle spesifikasi dan antarbahasa

Catatan:
- run.py memanggil compiler C# (Roslyn csc.dll) langsung dari folder .NET SDK Linux. Di Windows/macOS,
  ubah variabel CSC, REF, dan RT di run.py sesuai lokasi SDK, atau kompilasi GenA.cs/GenB.cs dengan `dotnet`/Visual Studio.
- results.json adalah hasil dari lingkungan di atas.
- Java byte = C# sbyte (8-bit bertanda).
