# Kann sich Schokolade erinnern?

[English](en.md) · [Anleitung für die Kursleitung auf Englisch](README.md)

## 1. Welches Stück hat den Umweg genommen?

Beide Stücke stammen aus derselben Schokolade und sind jetzt gleich warm. Eines ist direkt abgekühlt. Das andere wurde erst abgekühlt, dann leicht erwärmt und wieder abgekühlt. Mit diesem Umweg lässt sich beeinflussen, wie die Kakaobutter kristallisiert.

Schau dir das Spiegelbild des weißen Streifens an. Wo ist die Kante schärfer? Welches Stück hat wohl den Umweg genommen? Stimme mit **links**, **rechts** oder **unsicher** ab.

| Paar | Schärfere Kante | Mein Tipp | Auflösung |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

Wenn die Stücke die Plätze tauschen, wechselt die schärfere Kante dann auch die Seite?

## 2. Kann ein richtiger Messwert täuschen?

Stell dir ein Gitter mit 16 winzigen Magneten vor. Benachbarte Magnete können ihre Plätze tauschen. Wir kühlen viele Kopien dieses Gitters unter die Zieltemperatur ab. Wir warten, bis die **über alle Kopien gemittelte Energie** den Gleichgewichtswert für die Zieltemperatur erreicht. Jetzt stellen wir die Zieltemperatur ein und halten sie konstant.

Zeichne, wie sich die Abweichung vom erwarteten Energiewert entwickeln könnte. Sie beginnt bei null. **Bleibt sie dort, steigt sie oder fällt sie?**

<details>
<summary>Erst tippen, dann die Simulation aufdecken</summary>

| Zeit in Sweeps | Energieabweichung pro Magnet in Einheiten von J | Abstand zum Gleichgewicht |
| ---: | ---: | ---: |
| 0 | ≈ 0 | 0,01774 |
| 9 | +0,003507 | 0,00664 |
| 1.000 | +0,000441 | 0,00083 |

Ein Sweep umfasst 16 Tauschversuche. J gibt die Stärke der Wechselwirkung zwischen zwei Nachbarn an. Die letzte Spalte vergleicht die Wahrscheinlichkeiten aller Anordnungen mit denen im Gleichgewicht. Bei null stimmen sie überein.

Die mittlere Energie entfernt sich vom Zielwert, während die Verteilung dem Gleichgewicht **näherkommt**. Danach nähert sich auch die Energie wieder ihrem Zielwert. Diesen Verlauf nennt man **Kovacs-Buckel**.

[Simulationsdaten ansehen](../../results/kawasaki.csv) · [Kurven ansehen](../../results/comparison.png)

</details>

## 3. Was würde dich überzeugen?

Unterschiedlicher Glanz kann etwas über die Vorgeschichte verraten. Was müsstest du **über längere Zeit** beobachten, um auch bei Schokolade von einem Kovacs-Buckel zu sprechen?
