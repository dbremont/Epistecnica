---
tags: [note, technica, production, good, product, lock, hardware, security]
qa:
 - Is a lock a good or a service? The buyer purchases the object, but what is consumed is the security it provides.
 - The security quality of a lock is hard for a buyer to observe. Do standards and brands solve the information problem, or merely displace it?
 - When a lock becomes electronic and networked, does the good become a system — and who is then responsible for the security?
decomposition: BEGIN
  ### What social element type does this social instance belong to?

  **Lock belongs to the `Product` social element type** — the exchangeable outcome of production offered into a market; a good. Readable secondarily as a `Constitutive Technical Object` — the component of a door, container or access system. Its layer is **Multi**: ontic in the metal and the mechanism, synontic in the graded security, the brand and the standard. Its facet is **economic first, technical second**.

  It is not a service: the article is sold, owned and installed. It is not a system: the access-control system is the assembly of lock, key, door, frame, controller and policy around it. The good is the lock itself.

  ### What is this social instance?

  > A lock fixes *what is exchanged*: the article, its class, the security rating it is sold against, and the complementary key. The buyer purchases the object and the promise of exclusion; the installer integrates it into a door; the locksmith sustains it and duplicates its keys.

  ### What is the good classification?

  | Dimension | Classification |
  |---|---|
  | **Excludability and rivalry** | Private: excludable and rival |
  | **Durability** | Durable: long-lived, repeated use |
  | **Tangibility** | Tangible |
  | **Production process** | Secondary/manufactured; capital good for builders, consumer good for households |
  | **Use** | Final for households; intermediate for builders, OEMs, furniture and vehicles |
  | **Complementarity** | Keys, doors, frames, access-control systems, installation and key duplication |
  | **Customs heading** | HS 8301 — padlocks and locks of base metal; keys; parts |
END
---

# Lock

> A **lock** is a durable manufactured good: a mechanical or electronic fastening device released by a token (key, keycard, fingerprint, RFID), a secret (combination or password), or a one-sided mechanism. Its complementary good is the **key**, the token that operates it. The lock is sold as an article; what it delivers is **controlled access** — the exclusion of everyone who does not hold the token.

> This note is the **good**, not the mechanism. The production system that makes locks, the technique of lockmaking and the internal mechanism are the technical reading; the good is the article that is priced, bought, installed and replaced. The biochemical namesake is a different object entirely: see [Lock and Key Model](/view.html?p=notes/nature/result/lock-and-key-model.md).

## Formulation

(TBD)

## Classes and parts

| Class | Releasing principle | Typical use | Characteristic weakness |
|---|---|---|---|
| **Warded lock** | Wards block the wrong key; the right key has matching slots | Low-security doors, cabinets, heritage hardware | Skeleton keys open many warded locks |
| **Pin tumbler lock** | Pins are lifted to the shear line by the key's bitting | Doors, padlocks, the modern default | Picking, bumping and impressioning |
| **Wafer tumbler lock** | A single wafer per position is pushed to the shear line | Automobiles, cabinetry, low-cost locks | Cheap to produce, easy to bypass |
| **Disc tumbler lock** | Rotating detainer discs align a side bar | High-security padlocks and cylinders | Disc wear and specialised picking |
| **Lever tumbler lock** | Levers must be lifted to the right height | Mortise locks, older padlocks, safe locks | Lever manipulation and decoding |
| **Magnetic keyed lock** | Magnets move internal tumblers | Specialised and niche applications | Magnetic tampering and copying |
| **Electronic/keycard lock** | A reader validates a card or code and drives an actuator | Hotels, offices, access control | Credential cloning, wiring and power failure |
| **Smart lock** | A cryptographic credential over a wireless protocol | Residential and coworking access | Network attack surface and update dependence |

| Part | What it is |
|---|---|
| **Bolt / deadbolt** | The moving element that engages the frame or strike |
| **Cylinder / plug** | The rotating core that carries the tumblers and the keyway |
| **Tumbler set** | Pins, wafers, discs or levers that verify the key |
| **Shackle** | The U-shaped bolt of a padlock |
| **Actuator** | The motor or solenoid of an electronic lock |
| **Reader** | The keycard, keypad, biometric or RFID interface |
| **Key** | The token: the **bit** or blade carries the **bitting**, the **bow** takes the torque |

## The market

> Locks are sold into several distinct demand spaces, and the same factory may serve all of them at different quality tiers.

- **Residential** — households and landlords; replacement, renovation and new build; the DIY retail channel and the locksmith.
- **Commercial and institutional** — offices, schools, hospitals, hotels; master-key systems, access control and fire-code compliance.
- **Industrial and critical infrastructure** — utilities, transport, data centres; high-security cylinders, padlocks and monitored access.
- **Automotive** — door, ignition and steering locks integrated into the vehicle's electronics.
- **Furniture, luggage and cabinets** — low-cost wafer, cam and furniture locks.
- **OEM and construction** — the builder or manufacturer buys the lock as an intermediate good and installs it before the household ever sees it.

The supply side is concentrated at the top and fragmented below it. **Assa Abloy**, **Allegion** and **dormakaba** are the large global groups; **Master Lock** and **Kwikset** are familiar consumer brands; below them sit hundreds of regional and contract manufacturers. The tiers run from commodity padlocks to high-security cylinders certified against picking, bumping and drilling, and the price difference is the certification and the installed trust, not the brass.

The aftermarket matters as much as the first sale: **key duplication**, rekeying, installation, maintenance, master-key planning and, increasingly, access-control subscriptions. A lock is a durable good with a recurring service tail.

## Technical-object reading

> Read as a technical object, the lock is a **`Constitutive Technical Object`**: a component of a larger access system. The system has four elements — the credential (key, card, code, biometric), the verifier (the tumbler set or reader), the actuator (the bolt or motor), and the protected asset — and its security is the weakest of the four.

- [House System](/view.html?p=notes/technica/construction/house-system.md) — the door and envelope the lock is fitted to.
- [Mechanical System](/view.html?p=notes/technica/production/industry/imachinary/mechanical-system.md) — the mechanism family the lock belongs to.
- [Technical Object Taxonomy](/corpus/notes/technica/technical-object-taxonomy.html) — the classification of the technical object and its good reading.

This is why a good lock on a weak door, frame or hinge is not a secure system: the good is only one component, and the system property belongs to the assembly.

## Reading

The lock is a good that sells **security**, not metal. Four things follow:

- **The value is the protected asset and the probability of exclusion.** A lock that costs ten times more is worth it only if the asset behind it is worth more than the difference — which is why the market is segmented by what is being protected, not by the lock alone.
- **It is a credence good.** The buyer cannot easily verify the security rating, the pick resistance or the drill resistance before an attack. Standards, certification, insurance requirements and brand reputation are the institutions that make quality legible; without them, the market clears on price and the cheapest lock wins.
- **Complementarity creates an installed base.** Keys, doors, frames, master-key systems and key-duplication machines all have to fit. The lock-in is literal: the installed lock determines the key, the key determines the duplication channel, and the duplication channel determines who can copy access.
- **The system shift changes the good.** Electronic and smart locks move the attack surface from the keyway to the credential, the network, the firmware and the installer. The article becomes a node in an access-control service, and the responsibility for security moves from the locksmith to the vendor, the integrator and the user.

## References

- Wikipedia — [Lock and key](https://en.wikipedia.org/wiki/Lock_and_key).
- World Customs Organization — HS 2022, heading **8301**: padlocks and locks of base metal; clasps; parts; keys presented separately.
- [Good](/view.html?p=notes/social/good/good.md) — the good taxonomy this note is classified under.
- [Product](/view.html?p=notes/social/good/product.md) — the product reading of a good.
- [Products](/view.html?p=notes/technica/production/readme.md) — the product shelf this note is filed on.
- [House System](/view.html?p=notes/technica/construction/house-system.md) · [Mechanical System](/view.html?p=notes/technica/production/industry/imachinary/mechanical-system.md) — the technical-object context.
- [Technical Object Taxonomy](/corpus/notes/technica/technical-object-taxonomy.html) — the classification of the technical object.
- [Certification](/view.html?p=notes/social/collective/governance/domain/regulation/certification.md) — the standards and conformity reading.
- [Lock and Key Model](/view.html?p=notes/nature/result/lock-and-key-model.md) — the biochemical namesake, a different object.
