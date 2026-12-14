# Point de panne v0.1 · Fiche d’atelier / Workshop record

**Non testé sur matériel / Not hardware-tested.** Cette fiche ne contient aucun seuil de diagnostic validé. / This sheet does not define validated diagnostic thresholds.

## À remplir / Blank record

Date : ___ · Atelier / Workshop : ___ · Modèle et révision / Model and revision : ___ · Adaptateur : ___ · Appareils de mesure / Meters : ___  
Panneau seul / Standalone panel : ___ · Polarité vérifiée / Polarity checked : ___ · Référence saine / Known-good reference : ___

| Essai / Run | Éclairage stable ? / Stable light? | Charge / Load (Ω) | A : panneau / panel (V) | B : fiche / plug (V) | Shunt (mV) | Courant / Current (mA) | (A−B)/I (Ω) | Conclusion et motif / Result and reason | Durée / Time |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| À vide / Open circuit | | OFF | | | | | — | | |
| Faible charge / Light load | | 68 | | | | | | | |
| Charge forte / Higher load | | 33 | | | | | | | |
| Répétition / Repeat | | | | | | | | | |

Mesurer A et B entre les deux pôles de chaque point. L’ampèremètre n’est pas branché en série : lire la tension du shunt, puis calculer le courant. Pour 0,10 Ω, **1 mV correspond à 10 mA**. Pour la résistance de boucle, diviser l’écart A−B en volts par le courant en ampères. À vide, avec courant trop faible pour les appareils, éclairage variable ou valeurs incohérentes, ne pas calculer une résistance fiable. Si A est inaccessible, inscrire **indéterminé : panneau ou câble**. Ne pas traiter une valeur manquante comme zéro.

Measure A and B across their own terminals. Derive current from the shunt voltage: **1 mV corresponds to 10 mA** using a 0.10 Ω shunt. Divide A−B in volts by current in amperes. Do not report reliable loop resistance under open circuit, insufficient measurable current, changing illumination, or inconsistent readings. If A is inaccessible, mark **indeterminate: panel or cable**. Missing values are not zero.

## Exemples fictifs uniquement / Synthetic examples only

Charge de 33 Ω et shunt de 0,10 Ω, modèle résistif d’une source de 6 V. Les chiffres illustrent le raisonnement, pas un modèle de panneau réel ni un seuil de panne. / 33 Ω load and 0.10 Ω shunt, simple resistive model of a 6 V source. The figures illustrate the reasoning, not real PV behaviour or fault thresholds.

| Scénario / Case | A (V) | B (V) | Shunt (mV) | I (mA) | (A−B)/I (Ω) | Lecture / Interpretation |
|---|---:|---:|---:|---:|---:|---|
| Câble résistif / Resistive cable | 5.857 | 4.720 | 14.25 | 142.5 | ≈8.0 | Forte chute le long du câble / Large cable drop |
| Source affaiblie / Weak source | 4.749 | 4.720 | 14.25 | 142.5 | ≈0.2 | Faible chute le long du câble ; comparer A à la référence saine / Small cable drop; compare A with known-good reference |
| A inaccessible / A inaccessible | — | 4.720 | 14.25 | 142.5 | — | **Indéterminé : panneau ou câble / Indeterminate: panel or cable** |

Essai à l’aveugle : comparer au multimètre à accès et charges identiques. Noter aussi les erreurs et les abstentions, pas seulement la durée. / Compare against a multimeter in a blinded test with identical access and loads. Record errors and abstentions as well as time.
