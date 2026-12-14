# Fault Finder · Point de panne

[Lire en français](README.fr.md)

**Experimental passive bench v0.1. No physical prototype.** A TRM Open Hardware Studio project from [The Rebel Marketer](https://therebelmarketer.jlkreiss.com).

## Start here

- [Schematic in SVG, no KiCad required](Point-de-panne.svg), or [editable KiCad schematic](Point-de-panne.kicad_sch).
- [Blank workshop record and synthetic examples](RELEVE-ESSAI.md), in French and English.
- Check offline after extracting: `python3 verifier.py`.

## What the schematic shows

- **J1** accepts the plug of the panel, disconnected from the lamp, through a verified-polarity adaptor. The bench contains no power source and cannot power the lamp.
- **J5** accepts two probes on the panel side if both poles are accessible without damage. **J2** reads pair A; **J3** reads pair B at the plug. Use only floating battery-powered multimeters. Do not join the A and B negative points through the test instruments. Read A and B across their own two terminals, at the same time and under steady light.
- **S1** is an ON–OFF–ON break-before-make switch. 1 = common, 2 = 68 Ω, 3 = 33 Ω. The centre position disconnects both loads. Always start in the centre.
- **J4** reads the voltage across shunt R3. Current in amperes = voltage in volts ÷ 0.10 Ω. Use voltage mode, never current mode. Attach the sense connections as close to the resistor terminals as possible, separately from the load wires.
- **F1** is a proposed 0.5 A DC fuse. It does not limit current and cannot protect against every wiring error.

## Bench limits

For a standalone low-voltage **panel only**. Never connect a lamp, battery, charger or mains. Check polarity and verify that open-circuit voltage does not exceed 10 V before selecting a load. This provisional ceiling does not qualify any model or adaptor. At 10 V with a 33 Ω resistor and 5% tolerance, the upper-bound dissipation is 3.2 W. Use resistors rated at least 5 W with mounting and ventilation as specified by their datasheets, away from the enclosure and fingers. Choose S1 and the fuse holder rated for DC under the actual test conditions. No proprietary connector has been validated. This is neither a PCB nor a finished product.

## Reading and testing

Compare A and B under the same load. When current is measured reliably, (A−B)/I estimates the round-trip resistance of the cable and its contacts. To assess the panel, compare A with a known-good reference under equivalent lighting. If A is inaccessible, illumination changes, current is too low, or readings disagree, mark **indeterminate**. There are no validated diagnostic thresholds. Compare the bench against a multimeter in a blinded test using the same measurement access and loads. Record errors, abstentions and time. Include a resistive cable, a weak panel, both faults, a healthy setup and a trial with changing light.

Open Point-de-panne.kicad_pro or the schematic in KiCad, or view the SVG without KiCad. The XML records exported connectivity, and verifier.py checks wiring and a simplified resistive model. The [SolarAid manual](https://solar-aid.org/wp-content/uploads/2021/01/SolarAid_SM_Repair-Manual_A4-5-1-1.pdf#page=25) identifies the Sun King Pro2 reference; no assembly or test on that model has been carried out.

## Licences

| Files | Licence |
|---|---|
| KiCad schematic and project files, symbols, SVG export and XML netlist | [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0.txt) |
| README, workshop record and synthetic examples | [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt) |
| Verification script | [MIT](LICENSE-MIT.txt) |

Attribution: **The Rebel Marketer · TRM Open Hardware Studio (2026)**. SolarAid’s manual is linked, not redistributed.
