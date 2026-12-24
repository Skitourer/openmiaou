# Cat robot: European safety requirements

_Version of 23 December 2026_

## The chosen framework

For a robot made at home and used by the family, CE marking is in principle not mandatory: it targets products placed on the market. The [European guide on electromagnetic compatibility](https://ec.europa.eu/docsroom/documents/33601/attachments/1/translations/en/renditions/pdf) says that equipment built for one's own use is not considered as placed on the market. This is a reading of the texts, not legal advice. Selling the robot, or distributing it in a commercial setting, would change the answer.

The project still aims for the safety level of a **connected electric toy**, without the administrative steps. The toy directive covers children under 14.

| Text | What it brings here | Situation at the end of 2026 |
| --- | --- | --- |
| [Toy directive 2009/48/EC](https://single-market-economy.ec.europa.eu/sectors/toys/toy-safety_en) | The basis: mechanics, fire, chemistry, electricity, hygiene | Current reference |
| [Toy regulation (EU) 2025/2509](https://www.bakermckenzie.com/en/insights/toy-safety-directive-regulation) | Stricter chemistry, less accessible batteries, attention to mental health | Replaces the directive on 1 August 2030 |
| [Radio directive 2014/53/EU](https://www.legislation.gov.uk/eudr/2014/53/chapter/I) | Safety, radio interference, privacy and network | In force |
| [Cybersecurity regulation (EU) 2024/2847](https://cms.law/en/int/legal-updates/does-the-eu-cyber-resilience-act-apply-to-your-product-scope-definitions-and-the-product-classification-system-explained) | Updates and vulnerabilities of connected products | Fully applicable on 11 December 2027 |
| [AI regulation (EU) 2024/1689](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) | Saying clearly that one is talking to an AI | Personal use excluded, adopted as good practice |
| [Battery regulation (EU) 2023/1542](https://www.ul.com/news/eu-expands-portable-battery-removability-derogations) | Replaceable battery, with exceptions for some toys | Replacement: 18 February 2027 |

## The approved requirements

35 requirements are kept, some of them tightened or adapted. C1 and C2 are withdrawn. "Proposal" marks an addition without a reference text and "Project choice" a requirement changed during approval.

### Mechanics

| No. | Requirement | Origin |
| --- | --- | --- |
| M1 | No sharp edge, no point or wire end accessible, even after a fall | EN 71-1, 4.7 and 4.8 |
| M2 | Joints (neck, legs, tail, ears): no gap where a finger gets trapped. A gap that lets a 5 mm rod through must also let a 12 mm rod through | EN 71-1, 4.10.3, extended to all joints |
| M3 | Wheels, gears and linkages out of reach of fingers and hair | EN 71-1, 4.10.2, extended to hair |
| M4 | A moving part blocked by a hand stops or yields without injury | Toy directive; automatic stop: proposal |
| M5 | The robot withstands a fall and shocks without exposing the battery, a wire or a sharp part | EN 71-1, 8.5 and 8.7 |
| M6 | Speed limited to 4 km/h, and wheels cut off if the robot is lifted. Legs and tail stay active to get it up, with limited force. When the robot has fallen, whatever its position, the wheels may turn for a few seconds to get it up, without straining, with a stop if a wheel stalls or if the robot is lifted (project choice) | Proposal |
| M7 | Magnets: no strong magnet can come loose (flux index below 50 kG²mm² for any part that can be swallowed) | EN 71-1, 4.23 |

### Electricity and battery

| No. | Requirement | Origin |
| --- | --- | --- |
| E1 | Never more than 24 V DC in the robot | Toy directive, annex II, part IV |
| E2 | Mains supply separate from the robot, with a commercial CE-marked USB-C charger | Toy directive (transformer not built in); type of charger: proposal |
| E3 | Battery whose cells or pack comply with EN 62133-2, with a report or a manufacturer's sheet | EN IEC 62115 |
| E4 | Protection against overcharge, deep discharge, short circuit and overheating, independent of the software | Toy directive (protection in case of failure); detail: proposal |
| E5 | Fuse as close as possible to the battery | Proposal |
| E6 | Battery accessible only with a tool, and replaceable | Toy and battery regulations |
| E7 | A short circuit, a stalled motor or a failed component causes no flame, leak or overheating | EN 62115, abnormal operation tests |
| E8 | If the software crashes, the robot goes to a safe state: motors off, protections active | Toy directive, annex II, part IV |
| E9 | Cables away from moving parts, passages without edges, connectors impossible to reverse | EN 62115; connectors: proposal |
| E10 | Dock contacts without voltage when the robot is not there, harmless with a metal object or spilled water (project choice) | Passive safety requirement |
| E11 | Wheel motors cut off during charging | Proposal |

### Heat and fire

| No. | Requirement | Origin |
| --- | --- | --- |
| F1 | Touched surfaces: 45 °C at most everywhere | Project choice, stricter than EN 62115 |
| F2 | Battery compartment that does not sustain a flame: glow-wire resistance at 550 °C | EN IEC 62115, 18.2 |
| F3 | No easily flammable fur, fabric or foam | Toy directive, annex II, part II |
| F4 | Plastic close to the Pi, the motors and the battery chosen not to soften at the measured temperature | Proposal |

### Materials

| No. | Requirement | Origin |
| --- | --- | --- |
| C3 | Lead-free solder for outsourced boards; free choice for soldering done at home | Project choice |

### Sound and light

| No. | Requirement | Origin |
| --- | --- | --- |
| S1 | Volume limited to 80 dB(A) at 50 cm, with peaks below 110 dB(C), meowing included | EN 71-1, 4.20, strictest limit for a toy that is set down |
| S2 | LEDs and screens harmless to the eyes; never more than 3 flashes per second | Toy directive; flashing: proposal |
| S3 | Class 1 laser sensor, with no lens or added optics in front | EN 60825-1 and sensor datasheet |

### Radio, camera, microphone and data

| No. | Requirement | Origin |
| --- | --- | --- |
| D1 | Wi-Fi and Bluetooth modules already CE certified, with their original antenna | Radio directive; means: proposal |
| D2 | No default password and no access without a password. Administration of the Pi by key only (project choice) | EN 18031 |
| D3 | Parents control access and settings | EN 18031-2, toys |
| D4 | Images and sounds processed at home, never sent to the internet. Possible exception: an alarm mode turned on deliberately | Project choice, in the spirit of the radio directive |
| D5 | Indicator visible as soon as the camera or the microphone is active, and a simple way to cut them | Proposal |
| D6 | Security updates possible, and no needless service open on the network | Cybersecurity regulation |
| D7 | The robot says clearly that it is a machine, and its answers suit the children's age | AI regulation; suitability for age: proposal |
| D8 | No camera facing the public road. Guests and other people present are informed. "Guest" mode that cuts camera and microphone (project choice) | [CNIL](https://cnil.fr/fr/la-videosurveillance-videoprotection-chez-soi) (in French) |

### Instructions

| No. | Requirement | Origin |
| --- | --- | --- |
| N1 | One page of instructions: charging with an adult present, no unsupervised child under 3, what to do if the battery swells or heats up. An illustrated version for children (project choice) | EN 62115 for charging; rest: proposal |

## What is left aside

- **Steps for placing on the market**: CE marking, declaration of conformity, technical file, digital passport, laboratory tests.
- **ISO 13482 (personal care robots)**: this standard [excludes robot toys](https://www.iso.org/standard/53820.html).
- **Machinery regulation**: the toy requirements already cover the mechanical risks considered here. Its exclusions have not been checked in detail.
- **High-risk AI**: these obligations target products placed on the market, and will apply to products such as toys from [2 August 2028](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act).

## Limits of this list

The standards in force must be paid for. The numerical thresholds come from older editions that can be read online: EN 71-1 of 2014 and EN 62115 of 2005. The reference editions are EN 71-1:2014+A1:2018 and EN IEC 62115:2020. The temperature and noise thresholds and the charging rules therefore remain to be confirmed.

A new EN 71-1 was [published in January 2026](https://www.sgs.com/en-us/news/2026/02/safeguards-02826-en-71-1-2026-published-for-mechanical-and-physical-toy-requirements). In February 2026, it was not yet officially recognised for the toy directive.

## Sources

- [Toy directive, annex II, electrical properties](https://legislation.gov.uk/eudr/2009/48/annex/II/division/IV/data.xht) and [full annex II](https://legislation.gov.uk/eudr/2009/48/annex/II/data.pdf)
- [Toy regulation 2025/2509, partial text](https://consolidated-regulation.eu/regulation/regulation-eu-2025-2509-of-the-european-parliament-and-of-the-council-of-26-november-2025-on-the-safety-of-toys-and-repealing-directive-2009-48-ec/)
- EN 71-1, 2014 edition
- EN 62115, 2005 edition, and [draft amendment of the 2020 edition](https://standards.iteh.ai/catalog/standards/clc/33c8b68b-a060-4c06-8169-147f9ab625eb/en-iec-62115-2020-prab-2026)
- [IEC 62133-2 battery tests](https://www.batterydesign.net/legislation-rules-and-regulations/iec-62133-2/)
- [Recognition of the EN 18031 standards, decision (EU) 2025/138](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202500138)
- [REACH limits for children's articles, SGS summary](https://www.sgs.com/-/media/sgscorp/documents/corporate/brochures/sgs-cp-reach-applicable-to-juvenile-products-en.cdn.en.pdf)
- [VL53L5CX sensor datasheet](https://cdn.sparkfun.com/assets/6/e/3/0/6/vl53l5cx-datasheet.pdf)
- [AI regulation, article 2](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-2)
