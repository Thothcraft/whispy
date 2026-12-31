# `omi_level_meter.dart`

<small>`ui/components/omi_level_meter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_level_meter.dart)</small>

## enum `OmiLevelMeterSize`

## class `OmiLevelMeter extends StatelessWidget`

A three-step level meter, never a percentage: how sure Omi is about a person (confidence) or how
close a voice is to someone (voice match).

Neutral by design (INV-UI-1): filled steps use [OmiColors.textPrimary] and empty steps a faint
fill of the same colour; the level is carried by shape, not colour. A step that fills while on
screen animates in ([OmiMotion.standard], none under Reduce Motion), which is the "confidence
ticked up" moment after a label.

It is one accessibility node: [semanticsLabel] says what the level means ("Confidence: Likely").

### `build(BuildContext context)`
