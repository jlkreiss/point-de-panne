# Point de panne · Fault Finder
**Banc passif expérimental v0.1, non prototypé.** Un projet du TRM Open Hardware Studio, par [The Rebel Marketer](https://therebelmarketer.jlkreiss.com).

## Commencer ici / Start here

- [Schéma en SVG, sans KiCad](Point-de-panne.svg) ou [schéma modifiable KiCad](Point-de-panne.kicad_sch).
- [Fiche de relevé vierge et exemples fictifs](RELEVE-ESSAI.md), en français et en anglais.
- Vérification hors ligne après extraction : `python3 verifier.py`.

## Ce que montre le schéma
- **J1** reçoit la fiche du panneau débranché de la lampe, via un adaptateur à polarité confirmée. Aucune source n'est branchée dans le banc : il ne peut pas alimenter la lampe.
- **J5** reçoit deux sondes de mesure côté panneau, si les deux pôles sont accessibles sans dégradation. **J2** lit cette paire A ; **J3** lit B, côté fiche. Utiliser uniquement des multimètres flottants sur piles ; ne pas relier les points négatifs A et B entre eux par le matériel de mesure. Les tensions A et B se lisent chacune entre ses propres deux bornes, en même temps et sous lumière stable.
- **S1** est un commutateur non court-circuitant ON–OFF–ON. 1 = commun, 2 = 68 Ω, 3 = 33 Ω. Au centre, les deux charges sont déconnectées. Toujours démarrer au centre.
- **J4** mesure la chute sur le shunt R3 : courant en ampères = tension en volts ÷ 0,10 Ω. Brancher en mesure de tension, jamais en mode courant. Relier les prises de mesure du shunt au plus près des bornes de la résistance, séparément des conducteurs de charge.
- **F1** est un fusible candidat 0,5 A DC. Ce n'est pas un limiteur de courant et il ne protège pas de toutes les erreurs de branchement.

## Périmètre du banc
Réservé au panneau basse tension **seul**, sans lampe, batterie, chargeur ou secteur. Vérifier la polarité et que la tension à vide ne dépasse pas 10 V avant de sélectionner une charge. Ce plafond provisoire ne constitue pas une qualification du modèle ni de l'adaptateur. Avec 33 Ω à 5 % et 10 V, la dissipation en borne supérieure est 3,2 W ; utiliser des résistances de 5 W au minimum avec la ventilation et le montage exigés par leur fiche technique, loin du boîtier et des doigts. Pour S1 et le porte-fusible choisir des références spécifiées pour le courant continu, suivant les conditions réelles. Aucun connecteur propriétaire n'a été validé. Ce n'est ni un PCB ni un produit prêt à l'emploi.

## Lecture et test
Comparer A et B sous la même charge. Lorsque le courant est bien mesuré, (A−B)/I estime la résistance aller-retour du câble et de ses contacts. Pour suspecter le panneau, comparer aussi A à une référence saine sous éclairage équivalent. Si A est inaccessible, l'éclairage change, le courant est trop faible ou les résultats divergent, écrire **indéterminé**. Aucun seuil de diagnostic n'est validé. Comparer à l'aveugle l'outil au multimètre avec le même accès et les mêmes charges ; relever erreurs, abstentions et temps, en incluant un câble résistif, un panneau affaibli, les deux, un ensemble sain et un essai à éclairage variable.

Ouvrir Point-de-panne.kicad_pro ou le schéma dans KiCad ; le SVG est consultable sans KiCad. Le XML est la liste des connexions exportée, et verifier.py vérifie le câblage et un modèle résistif simplifié. Le manuel [SolarAid](https://solar-aid.org/wp-content/uploads/2021/01/SolarAid_SM_Repair-Manual_A4-5-1-1.pdf#page=25) sert de référence pour identifier la Sun King Pro2 ; aucun montage ni essai sur ce modèle n'a été effectué.

## English overview

Experimental passive bench. Two switched loads and three floating voltage readings help separate a cable drop from a weak solar source. Standalone panel only, never connect the lamp or battery. No PCB, prototype, or field thresholds validated. Open the KiCad project or view the SVG.

## Licences / Licenses

| Fichiers / Files | Licence |
|---|---|
| Schéma KiCad et fichiers de projet, symboles, export SVG et liste des connexions XML / hardware design files | [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) |
| README, fiche de relevé et exemples fictifs / documentation and synthetic examples | [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) |
| Script de vérification / verification script | [MIT](LICENSE-MIT.txt) |

Attribution : **The Rebel Marketer · TRM Open Hardware Studio (2026)**. Le manuel SolarAid est cité et lié, pas redistribué. / SolarAid’s manual is linked, not redistributed.
