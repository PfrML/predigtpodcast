# Mitten im Leben. Mit Gott.

Predigten aus der evangelischen Friedenskirche Vöcklabruck mit Pfarrer Markus Lang.

Der Workflow „Predigtpodcast“ prüft den öffentlichen SoundCloud-Feed stündlich zur Minute 17. Er zeigt bis zu 30 Predigten. Audio wird erst beim Abspielen von SoundCloud geladen. Die kompakte Ansicht öffnet sich mit #kompakt.

## Einrichtung und Wartung

GitHub Pages unter Settings → Pages auf GitHub Actions stellen. Der Standardbranch heißt main. Den ersten Lauf unter Actions → Predigtpodcast → Run workflow starten. Der manuelle Start baut die Seite auch bei unverändertem Feed neu. Änderungen am Quelltext auf main lösen ebenfalls einen Neubau aus.

Nach erfolgreicher Bereitstellung speichert der Workflow den Prüfsummenstand in stand.txt. Bei fehlgeschlagenem Abruf oder Deployment bleibt der zuletzt bestätigte Stand maßgeblich. Fehler unter Actions prüfen. Bei längeren Veröffentlichungspausen auf eine mögliche Deaktivierung des Zeitplans nach 60 Tagen ohne Repository-Aktivität achten.

Für den lokalen Test Python ab 3.10 mit Pillow und Zeitzonendaten verwenden. Mit python3 aktualisieren.py entsteht index.html.
