# Voce offline di Windows (Microsoft Elsa, it-IT) con i tempi di ogni parola.
# Uso: powershell -File voce_offline.ps1 <testo.txt> <uscita.wav> <uscita.json> <rate -10..10>
param([string]$Testo, [string]$Wav, [string]$Json, [int]$Rate = 0)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
Add-Type -ReferencedAssemblies System.Speech -TypeDefinition @"
using System; using System.Collections.Generic; using System.Speech.Synthesis;
public static class VoceOffline {
  public static string Parla(string testo, string wav, int rate) {
    var s = new SpeechSynthesizer();
    try { s.SelectVoice("Microsoft Elsa Desktop"); } catch { }
    s.Rate = rate;
    var parole = new List<string>();
    s.SpeakProgress += (o, e) => {
      parole.Add(e.AudioPosition.TotalSeconds.ToString(System.Globalization.CultureInfo.InvariantCulture)
                 + "\t" + e.Text);
    };
    s.SetOutputToWaveFile(wav);
    // formato nativo: con un formato forzato AudioPosition non torna con la durata
    s.Speak(testo);
    s.SetOutputToNull(); s.Dispose();
    return string.Join("\n", parole);
  }
}
"@
$t = [IO.File]::ReadAllText($Testo, [Text.Encoding]::UTF8)
$r = [VoceOffline]::Parla($t, $Wav, $Rate)
[IO.File]::WriteAllText($Json, $r, (New-Object Text.UTF8Encoding $false))
