# The World in One Day — Saturday 5 December 2026

[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/renprayoga/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/renprayoga/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image that sums up the world's news of **Saturday 5 December 2026**,
drawn as a newspaper front page: a bold masthead with the date, a lead
chart of Bitcoin falling below $50,000, the hostage crisis at Reko Diq,
three illustrated picture cards, and a two-column Day in Brief covering
24 stories across 4 continents.

## The day in the picture

- **Lead — Bitcoin below $50,000:** two years to the day after it first
  topped $100,000, the coin prints $49,369 as quantum fears spread —
  no attack has been shown, and the market sells anyway. The NSA urged
  an urgent move to post-quantum encryption on 2 December; eight tech
  giants backed it. BIP-360, the fix, is still only a proposal.
- **Hostages at Reko Diq:** militants storm Barrick's copper-gold camp
  in Balochistan and seize hostages, including foreigners. The army
  counts 3–4 held; the group claims 20+. A rescue operation is under way.
- **Kyiv struck again:** Russian ballistic missiles hit homes on Friday
  night — 2 killed, 12 hurt — the fourth day of strikes; missiles and a
  drone also fell on Poland.
- **Blast at the bomb lab:** five dead as a powder charge detonates at
  Russia's nuclear-weapons research centre in Sarov. Officials say no
  radiation — a closed city, no independent check.
- **Firing squad at Fort Hood:** Nidal Hasan faces the Army's first
  execution in 65 years, at 1 p.m. CST today, for the 2009 shooting.
- **Also today:** US payrolls fall 6,000 in November (jobless 4.0%);
  the House releases Nvidia chief Huang's China-chips testimony;
  Google and Mozilla drop the P-256 crypto standard after the NSA
  warning; a grenade wounds 3 soldiers in Beirut; Gaza floods; a
  migrant boat leaves Senegal with hundreds feared missing; 62 dead in
  Papua riots; Yoon's sentence cut to 23 years; Duterte testifies at
  her impeachment trial; González returns to Venezuela; Kenya's first
  commercial oil; AI cyberattacks hit Ghana's banks; the strongest
  El Niño since 1950; Houthi missiles target Riyadh; Nepal's first DNA
  identifications of flood victims; a 44.9°C heatwave in Australia;
  Kim Jong Un ends his China visit; India's Delimitation Bill passes;
  Estonia shuts its Russia border.

## How it works

`build_image.py` (at the bounty root, not part of the entry) renders the
front page once with Pillow into `entry.png` — a flat-illustration
broadsheet, 1024×1024, about 190 KB. `main.py` (Python 3.13, stdlib only)
validates that PNG (signature, IHDR size, full chunk walk to IEND with
per-chunk CRC checks, no trailing bytes, the 1 MiB / 1024×1024 gate
limits) and copies its bytes to `/output/entry.png`, so two runs write
byte-identical files. No network, no clock, no input.

Sources: Reuters, AP, BBC, CNN, WSJ — all facts as reported on
4–5 December 2026.
