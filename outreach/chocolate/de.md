# Kann sich Schokolade erinnern?

**Was die Oberfläche über die Vergangenheit verrät und wofür wir eine Zeitreihe brauchen**

[English](en.md) · [Leitfaden](leitfaden.md) · Oberstufe und Tag der offenen Tür · 15 Minuten

## 1. Welches Stück hat den Umweg genommen?

Beide Stücke stammen aus derselben geschmolzenen Schokolade und sind jetzt gleich warm. Eines ist direkt abgekühlt. Das andere wurde erst abgekühlt, dann leicht erwärmt und wieder abgekühlt. Mit diesem Umweg lässt sich beeinflussen, wie die Kakaobutter kristallisiert.

Schau dir das Spiegelbild des weißen Streifens an. Wo ist die Kante schärfer? Welches Stück hat den Umweg genommen? Stimme vor der Auflösung mit **links**, **rechts** oder **unsicher** ab. Tauscht die Plätze der Stücke. Wechselt die schärfere Kante mit?

| Paar | Schärfere Kante | Mein Tipp | Auflösung |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

**Eine Woche später.** Vergleiche, wenn möglich, ein älteres, direkt abgekühltes Stück mit seinem ersten Foto. Ist ein heller Belag entstanden? Was ist gleich geblieben? Eine Veränderung allein zeigt noch keinen Anstieg mit anschließender Rückkehr.

## 2. Wann wird wieder erwärmt?

![Zwei schematische Verläufe. Die Schokolade kühlt ab, wird auf Verarbeitungstemperatur erwärmt und kühlt wieder ab. In der Simulation bleibt die Temperatur nach dem Erwärmen konstant.](paths-de.svg)

Beide Wege führen von heiß zu kühler und dann ein Stück zurück. Beim Temperieren folgen wir einem Rezept. Wir prüfen dabei nicht, ob der Glanz bereits einen bestimmten Endwert erreicht hat.

In der Simulation können benachbarte Magnete auf einem Gitter mit 16 winzigen Magneten die Plätze tauschen. Wir kühlen viele Kopien des Gitters ab. **Wir warten, bis ihre mittlere Energie dem Gleichgewichtswert bei der Zieltemperatur entspricht.** Erst dann stellen wir diese Temperatur ein und halten sie konstant.

Zeichne, wie sich die Abweichung vom Energiewert im Gleichgewicht entwickeln könnte. Sie beginnt bei null. **Bleibt sie dort, steigt sie oder fällt sie?**

<details>
<summary>Erst abstimmen, dann die simulierte Energiekurve aufdecken</summary>

![Die simulierte Energie beginnt beim Zielwert, steigt rasch bis zu einem breiten Maximum und kehrt langsam zurück.](energy-de.svg)

Die mittlere Energie entfernt sich vom Zielwert, während die Verteilung der Magnetanordnungen dem Gleichgewicht näherkommt. Dann kehrt auch die Energie zurück. Diesen Verlauf nennt man **Kovacs-Buckel**.

Zwei große Beiträge heben sich beim Umschalten fast auf. Einer klingt rasch ab und macht den anderen sichtbar. Der schnelle Beitrag sinkt in etwa **1,4 Sweeps** auf 37 Prozent seines Anfangsbetrags, der langsame braucht dafür etwa **476 Sweeps**. Ein Sweep umfasst 16 Tauschversuche. J ist die Energieskala für zwei benachbarte Magnete. Von einer Markierung zur nächsten verzehnfacht sich die Zeit. Auf der logarithmischen Achse lässt sich der Start bei null nicht einzeichnen.

[Simulationsdaten ansehen](../../results/kawasaki.csv) · [Modellbeschreibung auf Englisch](../../METHODS.md)

</details>

## 3. Was hat die Schokolade gezeigt?

Erkläre es mit eigenen Worten. Was müsstest du als Nächstes messen, um bei Schokolade nach einem solchen Buckel zu suchen?

[Die Geschichte hinter dem Versuch lesen](https://uwarring82.github.io/kovacs-memory/essay.html?lang=de)
