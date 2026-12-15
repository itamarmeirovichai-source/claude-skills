# Private-label screening evidence: matched wood desk set, Sprinter rear-door panels, chinchilla hardwood bundle (Set L)

- **Model being evaluated:** PRIVATE LABEL. We design and brand the product, a factory makes it to order, it ships by sea to a US 3PL, and the 3PL ships each order to the customer. This is not dropshipping. Spend so far: $0. No supplier was contacted.
- **Market:** US, USD. **Access date for every URL:** 2026-12-15 unless stated otherwise.
- **Tags:**
  - OBSERVED = I saw it on the fetched page.
  - REPORTED = it comes from a search-engine snippet or summary, a third-party article, or a seller or supplier claim.
  - UNKNOWN = I could not observe it.
  - ASSUMED = my own planning assumption, used only in arithmetic and always labelled. It is not evidence.
- **Blocked or limited sources (I did not try to get around any of them):**
  - hts.usitc.gov returned HTTP 403, so official HTSUS rates were **not** observed. Duty figures come from a third-party tariff site (tariffs.wove.com) and are REPORTED.
  - grovemade.com and nomadicsupply.com returned HTTP 403.
  - chewy.com returned HTTP 429.
  - vanlandstore.com product page returned 404.
  - open-gov.usebase.io timed out.
  - The CRS tariff PDF (everycrsreport.com) did not extract as text.
  - ShipMonk and ShipBob pricing pages publish no numbers. They are quote-only (OBSERVED).
  - Amazon and Walmart were not fetched (snippets only, per earlier runs). Etsy was seen only through snippets.
- **Prior-run evidence reused (not re-observed today):** `products_I.md` (desk set: Oakywood, Branch, Target pieces) and `absence_map_K.md` (Sprinter panels, chinchilla ledges, including the Target search pages OBSERVED there).
- **Factory prices are list prices on B2B pages.** They are not quotes and exclude custom tooling, branding, packaging and samples. No supplier is verified.
- **Review counts are small, self-selected samples.** They are not population rates.

---

## Shared assumptions (all three candidates)

### Sea freight, China to US West Coast (2026)
| Item | Figure | Tag | URL |
|---|---|---|---|
| LCL spot, Shanghai to Los Angeles, CFS-to-CFS | **$477.13 per CBM** (1 CBM, up to 1,000 kg), read 2026-12-09. Earlier readings: $507.82 (Oct 15), $501.82 (Nov 2 and 20). West Coast average $603. Excludes origin charges, ISF, customs entry, duties, insurance and US delivery. Transit about 18 days | OBSERVED | https://gatewaylines.com/news/december-2026-lcl-rates-shanghai-los-angeles-down |
| FCL comparison (early Dec 2026) | 20' to Long Beach **$5,677**; 40' **$7,114** | OBSERVED | same page |
| LCL quote example | Flexport: about $1,068-1,268 for 5 CBM Qingdao to LA (about $210-250/CBM all-in), valid to 2026-08-01 | REPORTED (snippet; the Flexport page showed no rates when fetched) | https://www.flexport.com/rates/shanghai-china/los_angeles-ca-usa |
| Generic guide range | $40-80 per CBM ocean base, plus origin CFS $80-150 per shipment and destination fees | REPORTED | https://www.searates.com/blog/post/shipping-from-china-to-usa-sea-freight-guide-2026 ; https://suaidglobal.com/insights/lcl-cost-per-cbm/ |

**Planning rates (ASSUMED):**
- **Low: ~$267/CBM all-in.** A 20' FCL at $5,677 holds about 25 usable CBM (ASSUMED), plus about $1,000 for brokerage, ISF and drayage (ASSUMED). This only applies at roughly 20 CBM or more.
- **High: ~$577-727/CBM.** This is the $477 CFS-CFS spot rate plus $100-250/CBM for brokerage, ISF, drayage and 3PL delivery at small LCL volumes (ASSUMED).
- The generic $40-80/CBM guides look far too low next to the December spot board. I did not use them.

### US duty (China origin)
| Item | Figure | Tag | URL |
|---|---|---|---|
| HTS 4421.91.98 (other articles of bamboo; "bamboo desk organizer") | MFN 3.3% + 37.5% Chapter 99 surcharges = **40.8% total**, per "CBP HTS reference file" dated 2026-11-09 | REPORTED (third-party site; official HTSUS blocked) | https://tariffs.wove.com/us/tariff/4421.91.98/bamboo-desk-organizer |
| HTS 4421.99.98 (other articles of wood; "wooden laptop stand") | MFN 3.3% + 37.5% = **40.8%** | REPORTED | https://tariffs.wove.com/us/tariff/4421.99.98/wooden-laptop-stand |
| Competing classification | A 2001 CBP ruling put a wooden desktop monitor stand/organizer under **4420.90.80** (wooden furniture-type articles not in Ch. 94). Rate today UNKNOWN | REPORTED | search summary citing open-gov.usebase.io rulings (page timed out) |
| HTS 4202.92.97 (textile-surface containers, "tool organizer bag") | MFN 17.6% + surcharges = **52.6%** | REPORTED | https://tariffs.wove.com/us/tariff/4202.92.97.00/canvas-tool-organizer-bag/from/CN |
| China tariff context | IEEPA tariffs struck down 2026-02-20, with collection stopped 2026-02-24. A temporary 10% Section 122 tariff ran Feb-Jul 2026. A Section 301 12.5% action on PRC goods was reported for July 2026. Sources disagree on whether it was imposed or only proposed | REPORTED | https://www.everycrsreport.com/files/2026-02-26_IF12990_7ab2239b1490ef7489dd800010ce8bc03b33701e.html ; search summary |
| Section 232 (wood products, auto parts) | Coverage of these specific items: **UNKNOWN**. Taiwan-origin wood products and auto parts were modified in June 2026, which shows wood is in scope for some goods | REPORTED | https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/june-15th/us-ita-ustr-notice-modifies-tariffs-tw-origin |
| Lacey Act plant-product declaration for Ch. 44 wood/bamboo | Whether it applies: **UNKNOWN** (not checked). This must be checked before import | UNKNOWN | n/a |

**Working duty assumption:** about 41% of FOB value for wood or bamboo items (4421), and 41-53% for textile Sprinter panels. Every rate needs confirmation from a licensed customs broker. The rate for Vietnam-origin goods is UNKNOWN. It is the cheapest check that could change candidate A's economics.

### 3PL and parcel shipping
| Item | Figure | Tag | URL |
|---|---|---|---|
| ShipMonk, ShipBob public pricing | No rates published. Custom quote only. ShipBob says plain boxes are free | OBSERVED | https://www.shipmonk.com/pricing ; https://www.shipbob.com/pricing/ |
| Pick/pack per B2C order | Survey average $3.20 (Fulfill.com). $1.50-3.00 single-SKU (Buske). $1.80-4.00 first item (Cart.com). Extra items $0.30-0.75 | REPORTED | https://fulfill.com/3pl-pricing ; https://www.buske.com/blog/how-3pl-pricing-works-a-complete-guide ; https://cart.com/blog/3pl-fulfillment-pricing |
| Storage | $18-25 per pallet per month (survey average $20.17). Receiving $5-15 per pallet | REPORTED | same sources |
| UPS Ground list rates, Zone 5 | 10 lb $20.46; 20 lb $26.97. Residential surcharge about $6.50 plus fuel is extra | REPORTED (secondary site; UPS guide not fetched) | https://www.ship.com/post/ups-vs-usps-2026 |

3PL negotiated parcel rates are UNKNOWN. In the per-order estimates below I ASSUME the 3PL's rate is 25-45% below UPS list.

---

## L1 (lead): Matched wood desk set (power-strip cable box + monitor riser + under-desk cable tray, one finish)

### 1. Factory unit cost at MOQ
| Component | Listing | Price tiers / MOQ | Material | Tag | URL |
|---|---|---|---|---|---|
| Monitor riser | "Wooden Monitor Stand Riser with Storage Organizer" | **$19.50 (2-199), $15.20 (200-999), $9.10 (≥1,000)**. Custom logo MOQ 40. No dimensions or weight; supplier not named | Bamboo ("FSC-certified" claim) | OBSERVED | https://www.alibaba.com/product-introduction/Wooden-Monitor-Stand-Riser-with-Storage_62513750644.html |
| Monitor riser | Caoxian supplier bamboo riser | **$7.70-8.00, MOQ 500** | Bamboo | REPORTED | https://www.alibaba.com/wholesale/small-table-riser_3.html (search summary) |
| Cable box | Caoxian Keyu bamboo/wood box with magnetic lid | about **$4.20-4.62, MOQ 100** (snippet figure garbled) | Bamboo/wood | REPORTED | https://alibaba.com/showroom/cable-tidy-box.html |
| Cable box | Shandong Chengyang acacia rectangular cable box | **$5.70-6.80, MOQ 200** | Acacia | REPORTED | same showroom (snippet) |
| Under-desk tray (wood) | No bamboo or wood under-desk tray with a public price found. Prior run found wood trays on Alibaba only at MOQ 200, price not recorded. Mesh-metal comparison: $5.92 (300-499), $5.68 (500-999), $5.34 (≥1,000) | UNKNOWN (wood); REPORTED (metal) | https://www.globalsources.com/Patch-panel/Cable-Management-1209532884p.htm |
| Made-in-China | No bamboo cable-box FOB listing surfaced in search | UNKNOWN | n/a |

**Set FOB estimate:**
- Low = riser $7.70 + box $4.20 + wood tray $5 (ASSUMED) + branding/gift carton $1 (ASSUMED) = **~$18**.
- High = $15.20 + $6.80 + $10 (ASSUMED) + $3 (ASSUMED) = **~$35**.

**Realistic MOQ:** 300-500 sets. The OBSERVED and REPORTED tiers break at 200, 500 and 1,000. A custom matched finish and a custom tray probably need one factory to make all three pieces. That is UNKNOWN until quoted.

### 2. Freight, duty, carton
- **Carton sizes from listings:**
  - Bamboo 24" riser package 64 x 21 x 15 cm, 3 kg net (REPORTED, https://www.walmart.com/ip/24in-Bamboo-Computer-Laptop-Monitor-Stand-Office-Desktop-Riser-Organizer-Rack/3989029939).
  - Large bamboo cable box: 33 x 14 x 14 cm, 0.57 kg (onceit.co.nz) to about 1.8 kg (Relaxdays) (REPORTED, https://www.onceit.co.nz/products/5147345/cable-management-box-with-bamboo-lid-l ; https://www.manomano.co.uk/p/relaxdays-cable-box-for-2-socket-strips-bamboo-hxwxd-165-x-44-x-16-cm-hide-cables-socket-box-natural-85049313).
- **ASSUMED set shipper:** about 66 x 24 x 30 cm = **0.0475 CBM**, 5.5-7 kg gross.
- **Freight per set:** 0.0475 x $267-727 = **$12.70-34.50**.
- **Duty per set:** 40.8% x $18-35 FOB = **$7.30-14.30** (REPORTED rate; 4421.91.98 if bamboo, 4421.99.98 if other wood; 4420.90 possible).
- **Landed at 3PL per set:** **~$38 (low) / ~$59 (base: FOB $26, duty $10.60, freight $22) / ~$84 (high).**

### 3. Demand evidence for the matched or branded form
| Source type | Evidence | Tag | URL |
|---|---|---|---|
| Premium DTC bundle | Oakywood "Desk Shelf Bundle" (shelf + drawer) **$289**, compare-at $361, "Best Seller" label near gallery (not clearly attached to this bundle). Ships from Poland, 5-7 business days to US | OBSERVED | https://oakywood.shop/products/desk-shelf-bundle |
| Brand-level reviews | Oakywood Trustpilot: **1,872 reviews**, TrustScore 4.6 (492 in last 12 months). Top complaint is price ("so unbelievably overpriced") | OBSERVED | https://www.trustpilot.com/review/oakywood.shop |
| Premium DTC bundle (EU) | Woodcessories "Desk Bundle" (walnut laptop stand + monitor stand with shelf) **€179.90** (reg. €219.80). Large dual €339.90. Page shows 4.8/5 from "1200+" / 1,804 reviews (store-level) | OBSERVED | https://en.woodcessories.com/products/desk-bundle-small-single-walnuss |
| Premium DTC | Grovemade Monitor Stand $160 standalone. "Desk Bundle" in walnut exists (price not visible; site 403) | REPORTED | https://grovemade.com/product/wood-monitor-stand/ ; https://grovemade.com/walnut-monitor-stand-bundle-specs/ |
| Editorial | Yanko Design on Oakywood Desk Shelf Pro (2025-12-16). Gear Patrol "Grovemade, the Apple of Desk Organization". Luxe Digital Oakywood review | REPORTED | https://www.yankodesign.com/2025/12/16/oakywood-desk-shelf-pro-holds-100kg-and-hides-clutter-in-wood-drawers/ ; https://www.gearpatrol.com/home/a36110924/grovemade-desk-shelf-pad-accessories/ ; https://luxe.digital/lifestyle/home/oakywood-desk-shelf-review/ |
| Mass retail (component level) | Target Threshold Wood Cable Management Box $20, 4.6 (31). Threshold Desktop Monitor Riser $50, 4.2 (14) | OBSERVED | https://www.target.com/s?searchTerm=wood+desk+organizer+set+monitor+riser |
| Etsy | Custom walnut risers with shelves mostly $80-170 | REPORTED | https://www.etsy.com/listing/1422063053 |

**Read:**
- Branded wood desk setups are proven at $180-290 per bundle (Oakywood and Woodcessories have about 1,800-1,900 store reviews each).
- I found no direct demand signal (reviews, search volume) for the exact trio of power-strip box + riser + under-desk tray. Demand for the trio is UNKNOWN.

### 4. Absence check
| Retailer | Result | Tag | URL |
|---|---|---|---|
| Target | No matched set on page 1. Separate Threshold riser $50 + wood cable box $20 = $70. No wood under-desk tray | OBSERVED | https://www.target.com/s?searchTerm=wood+desk+organizer+set+monitor+riser |
| Walmart | Bamboo risers $38.95-79.99, bamboo-lid cable box, metal mesh under-desk tray $14.59. **No bundled matched set** found. Kate & Laurel 3-pc walnut-and-brass organizer set $79.99 (no riser or cable box) | REPORTED | https://www.walmart.com/c/kp/bamboo-monitor-stand ; https://www.walmart.com/ip/Kate-Laurel-Briggs-Mid-Century-Wood-Monitor-Stand-Desktop-Organizer-26x10-5x4-Walnut-Brown-Modern-Desk-Organizer-Keyboard-Office-Supplies/217827185 |
| Amazon | **No single bundle.** Closest: KIRIGEN sells a paulownia cable-box 2-pack with a matching-finish monitor stand shown in its comparison table, sold separately. Nature Supplies wood cable-box sets. BONTEC/ROCDEER risers | REPORTED | https://www.amazon.com/Kirigen-Wood-Cable-Management-Box/dp/B09H4BSCFS ; https://www.amazon.com/BONTEC-Organizer-Ergonomic-Cellphone-Management/dp/B0C4T34L9Y |

**Result: ABSENT as a bundled set. PRESENT and cheap as separate pieces** (Target $70 for two of the three pieces). A buyer could assemble a near-match for about $85-100. KIRIGEN shows that a coordinated-finish family already exists on Amazon.

### 5. Defensibility and IP
- **What could make it defensible:**
  - A distinctive, consistent design language across the three pieces: shared edge profile, joinery and finish.
  - A wood under-desk tray. None was found at retail; Oakywood's tray is steel (prior run).
  - A box sized for common power strips with a cord-pass-through system.
  - Brand and content: desk-setup photography and creator seeding.
  - A US **design patent** on the set's ornamental features is possible in principle. Cost and timeline: UNKNOWN (not checked).
- **Weakness:** Chinese bamboo factories already make every component. A copy of a successful set could appear fast. Design patents protect appearance only.
- **IP risk:**
  - No Grovemade or Oakywood design patents surfaced in search (REPORTED, weak: I did not run an assignee search on Google Patents or USPTO).
  - USD477282 (table-edge interconnect enclosure) surfaced as a nearby design patent (REPORTED, https://patents.google.com/patent/USD477282).
  - Avoid "Oakywood", "Grovemade", "Threshold" and "KIRIGEN" in copy, and avoid copying Grovemade's edge profile (a MakerWorld clone cites it).
  - Overall risk: **low-moderate** pending a real design-patent search.
- **Safety and compliance:** The box holds a customer's power strip, which raises heat and ventilation concerns. Sell it with no electrical parts. Vent slots are needed, and that is a design requirement. Riser load rating must be stated. Lacey Act applicability: UNKNOWN.

### 6. Capital at risk
| MOQ | FOB | Freight (at $267-727/CBM) | Duty 40.8% | Samples/design (ASSUMED) | Total |
|---|---|---|---|---|---|
| 300 sets (14.3 CBM, LCL) | $5.4k-10.5k | $3.8k-10.4k | $2.2k-4.3k | $0.5k-2k | **~$12k-27k** |
| 500 sets (23.8 CBM, about one 20' FCL) | $9k-17.5k | ~$6.7k (FCL) to $17.3k (LCL) | $3.7k-7.1k | $0.5k-2k | **~$20k-44k** |

3PL storage is extra: about 8-12 pallets x ~$20/month (REPORTED rate).

### 7. Selling price and per-order fulfillment
- **Price: $139-149, free shipping.** Basis for that range:
  - Target's two-piece separates come to $70 and include no tray (OBSERVED).
  - Branded bundles sell at €179.90-$289 (OBSERVED).
  - Grovemade's single stand alone is $160 (REPORTED).
  - Above $169 we would face Oakywood and Woodcessories reputations head-on.
- **Fulfillment per order:**
  - Pick/pack $2-4 (REPORTED range), plus packaging $0-2 (ASSUMED).
  - Parcel about 26 x 9.5 x 12 in. Dimensional weight about 21 lb vs about 13-15 lb actual.
  - UPS list 20 lb Zone 5 is $26.97 + residential (REPORTED). Negotiated 3PL rate ASSUMED $15-25.
  - **Total: ~$18-31 per order.**
- **Contribution before ad spend at $149**, after payment fees (about 3%, ASSUMED): **~$9 (worst) / ~$60 (base) / ~$89 (best)**. Against the $20-60 CAC from the brief, only the base and best cases clear it.

---

## L2: Modular rear-door storage panels, Mercedes Sprinter VS30 (2019+)

### 1. Factory unit cost at MOQ
| Item | Listing | Price / MOQ | Tag | URL |
|---|---|---|---|---|
| Exact item | No Alibaba, Made-in-China or Global Sources listing for Sprinter rear-door panels found | UNKNOWN | search summaries |
| Proxy: fabric backseat organizer, 9 pockets, 200D | **$1.90 (500-999), $1.80 (≥1,000)** | REPORTED | https://alibaba.com/showroom/car-organizer.html (snippet) |
| Proxy: custom trunk organizer with rigid PVC panel | **$6.30 (500-999)** | REPORTED | https://www.alibaba.com/product-introduction/best-performance-customized-car-trunk-organizer_1601029181997.html |
| Proxy: OEM supplier MOQ | "OEM services available with MOQ: 1000pcs" | REPORTED | search summary (Global Sources supplier profile) |
| Proxy: laser-cut aluminum panel (for a MOLLE version) | $20.38-58.56 per m², MOQ 100 m² (decorative wall panel, not vehicle) | REPORTED | search summary (Alibaba) |
| Construction benchmark | White Top Adventures: 900D Oxford shell, 210D lining, **5 mm PP honeycomb core**. VanEssential: "recycled UV-resistant materials including rigid honeycomb board", mesh and zip pockets | REPORTED / OBSERVED (VanEssential at vanlifeoutfitters) | https://www.vanlifeoutfitters.com/products/sprinter-rear-door-storage-panel-lower-2019-vs30-pair |

**FOB per pair:** **ASSUMED $12-30** for a textile + honeycomb pair at 500 pairs, and $25-60 for an aluminum MOLLE pair. Both need a real quote. Fixture and pattern costs: UNKNOWN.

**MOQ:** 500-1,000 per SKU (REPORTED proxies). Fitment multiplies SKUs: VS30 vs NCV3, and lower, middle or upper panel.

### 2. Freight, duty, carton
- **Carton (ASSUMED):** flat pair about 75 x 45 x 6 cm = **0.02 CBM**, 2.5-3.5 kg.
- **Freight:** 0.02 x $267-727 = **$5-15 per pair**.
- **Duty:**
  - If classified as a textile-surface container (4202.92.97): **52.6%** (REPORTED).
  - If classified as a motor-vehicle body accessory (8708.29): base and Section 232 auto-parts status UNKNOWN.
  - Working assumption: 41-53%.
- **Landed per pair: ~$23 (low: FOB $12 + duty $6 + freight $5) / ~$61 (high: $30 + $16 + $15).**

### 3. Demand evidence
| Source type | Evidence | Tag | URL |
|---|---|---|---|
| Specialist retail | VanEssential VS30 lower pair **$199.95**, free shipping (vanlifeoutfitters). $239.95 at other retailers. Store-level Google rating 5.0 from 170+ reviews (not product-specific) | OBSERVED | https://www.vanlifeoutfitters.com/products/sprinter-rear-door-storage-panel-lower-2019-vs30-pair |
| Award | VanEssential product "Storage Product of the Year 2025", Outdoor Innovation Awards | REPORTED | search summary |
| Competing brands | White Top Adventures (bundle $422.95), MELIPRON (lower, middle, full set; price UNKNOWN), Flatline Van Co MOLLE set $949.50 sale, Sandy Vans, Featherbuilt, ROLEF, Van der Moon | REPORTED | https://nomadicsupply.com/product-brand/melipron/ ; https://flatlinevanco.com/collections/transit/products/sprinter-rear-door-molle-panels ; absence_map_K.md |
| Market size | Sprinter US sales about 33,350 in 2025 (down from 43,425 in 2024), per GoodCarBadCar. Mercedes-Benz Vans US about 40,000 in 2025. Share converted to camper use: UNKNOWN | REPORTED | https://www.goodcarbadcar.net/2025-u-s-commercial-van-sales-figures-by-model-with-rankings/ ; https://www.businesswire.com/news/home/20260112093760/en/ |
| Product reviews | No product-level review counts found | UNKNOWN | n/a |

### 4. Absence check
| Retailer | Result | Tag | URL |
|---|---|---|---|
| Target | None on page 1 (household door organizers only) | OBSERVED (prior run) | https://www.target.com/s?searchTerm=sprinter+van+door+organizer |
| Walmart | Not found with two phrasings | REPORTED (prior run) | absence_map_K.md |
| Amazon | **Present:** VanEssential (upper pair $74.25, middle/lower $222.85, bundle $519.95) plus generics VANNCAMP, KUAFU, Acouto (prices not visible). Today's search found no generic price | REPORTED | absence_map_K.md ; https://www.amazon.com/dp/B0D8B6S54M |

**Result: PRESENT (price UNKNOWN for generics).** This is not an untouched form. At least seven specialist brands exist, and Chinese generics are already on Amazon.

### 5. Defensibility and IP
- **What could make it defensible:**
  - Fit-specific engineering per van generation, for example door-handle clearance and factory pocket compatibility.
  - A modular attachment standard (MOLLE or rail) that ties future add-ons into one system.
  - Van-build community content.
- **Weaknesses:**
  - Fitment is easily measured and copied.
  - The market is small and shrinking: Sprinter sales were down about 23% in 2025 (REPORTED).
  - Fitment errors (VS30 vs NCV3, roof height) drive returns.
- **IP risk:**
  - No patents or "patent pending" notices found (REPORTED, weak).
  - VanEssential, White Top and Flatline trademarks must be avoided.
  - "Mercedes-Benz" and "Sprinter" may appear only as fitment descriptors (nominative use). No logos.
  - Overall risk: **moderate.**

### 6. Capital at risk
- One SKU (VS30 lower pair) x 500: FOB $6k-15k + freight about $2.7k-7.3k (10 CBM LCL) + duty $3k-8k = **~$12k-30k**.
- Two SKUs x 500: **~$23k-60k**.
- Aluminum version: higher, with tooling UNKNOWN.

### 7. Selling price and per-order fulfillment
- **Price: $169-189 per pair, free shipping.** This undercuts VanEssential's $199.95 floor (OBSERVED) while staying far above the generic import tier.
- **Fulfillment:**
  - Parcel about 30 x 18 x 3 in, dimensional weight about 12 lb.
  - Parcel cost ASSUMED $11-18, plus pick/pack $2-4.
  - **Total: ~$13-22 per order.**
- **Contribution before ad spend at $179:** **~$90-138.** This is the best unit margin of the three, but it depends on an unquoted FOB and an unresolved duty classification.

---

## L3: Hardwood or kiln-dried pine chinchilla/rabbit furniture bundle (ledges + platform + hideout)

### 1. Factory unit cost at MOQ
| Item | Listing | Price / MOQ | Tag | URL |
|---|---|---|---|---|
| Wooden hamster 2-chamber hideout | "Wooden Hamster Secret Peep Shed" | **$1.00-4.00 per piece, MOQ 500**. Solid wood. No dimensions; supplier location not shown | OBSERVED | https://www.alibaba.com/product-introduction/Wooden-Hamster-Secret-Peep-Shed-2_1601424156679.html |
| Poplar small-pet shelter (Yiwugo) | CN¥16.5 (1 pc) to **CN¥14.3 (≥100)** | REPORTED | https://en.yiwugo.com/product/detail/986527930.html |
| Pine ledges / platforms | No B2B listing with price found | UNKNOWN | search summaries |

**Bundle FOB (ASSUMED):** 6 ledges + 1 platform + 1 hideout + stainless hardware = **$5-12**. Kiln-drying, the "no glue, no finish" requirement and the species (pine vs poplar vs hardwood) must be specified and verified. **MOQ:** about 500 per component (OBSERVED for the hideout).

### 2. Freight, duty, carton
- **Carton (ASSUMED):** about 35 x 25 x 15 cm = **0.013 CBM**, 2-3 kg.
- **Freight:** **$3.50-9.50 per bundle.**
- **Duty:** 4421.99.98 at **40.8%** (REPORTED) = $2-5.
- **Landed: ~$10.50-26.50 per bundle.**

### 3. Demand evidence
| Source type | Evidence | Tag | URL |
|---|---|---|---|
| Specialist on Chewy | CrazyCritterThings 10-count kiln-dried pine ledges **$40.99** (list $49.99), "made in Hawaii". "Cage to Castle" bundle (sky-high lanai + 9 ledges). A Chewy reviewer says the maker sells it on Etsy for **$58.29** | REPORTED (Chewy 429) | https://www.chewy.com/crazycritterthings-kiln-dried-pine/dp/382677 ; https://www.chewy.com/crazycritterthings-cage-to-castle/dp/382684 |
| Etsy | Bundles from a $37.60 15-piece sale (orig. $80) up to $126.90 (orig. $269.99). Prior run found $109.95-168.95 bundles | REPORTED | https://www.etsy.com/listing/1260076736 ; https://www.etsy.com/listing/1066590433 |
| Mass-brand hideout | Kaytee Chin-Hut 3.2 stars from 105 ratings; a complaint about a "stink smell" | REPORTED | https://www.chewy.com/kaytee-chin-hut-small-pet-hideout-775/dp/128967 |
| Vet guidance | Pine must be kiln-dried (unprocessed pine oils can harm the respiratory tract). Cedar is unsafe. Sources disagree on maple and oak | REPORTED | https://www.merckvetmanual.com/multimedia/table/wood-for-use-with-chinchillas ; https://www.petpoisonhelpline.com/uncategorized/chinchilla-bedding-danger/ |
| Population size | US chinchilla-owning households: UNKNOWN (not found) | UNKNOWN | n/a |

### 4. Absence check
| Retailer | Result | Tag | URL |
|---|---|---|---|
| Walmart | 10-piece kiln-dried pine ledge set **$39.99**, sold and shipped by CrazyCritterThings. Generic double-layer platforms and hideouts about $6-40 | REPORTED | https://www.walmart.com/ip/10-Piece-Kiln-Dried-Pine-Wooden-Ledges-Steps-Platforms-for-Chinchillas-Rats-Birds-Degu-Sugar-Gliders-Squirrels-and-other-Caged-Critters/2764605188 |
| Target | None on page 1 | OBSERVED (prior run) | https://www.target.com/s?searchTerm=chinchilla+ledges |
| Amazon | 10-piece set and a generic 11-piece set found, prices UNKNOWN | REPORTED (prior run) | absence_map_K.md |

**Result: PRESENT at parity** (Walmart $39.99 vs Chewy $40.99). This is the same maker selling across every channel, not a cheap mass-retail copy.

### 5. Defensibility and IP
- **What could make it defensible:**
  - A coordinated bundle sized to popular cages, for example Critter Nation.
  - A safety-first brand: species and kiln-drying documentation, no glue, stainless hardware.
  - Chew-through items create repeat purchase.
- **Weaknesses:**
  - Buyers value "handmade in USA" (the incumbent advertises it). A China-made chew item invites suspicion about wood treatment.
  - The ticket is low.
  - Shipping weighs heavily against a $60 price.
  - The niche is small.
- **IP risk:** low. No patents found (weak search). Avoid "CrazyCritterThings" and "Cage to Castle".
- **Safety:**
  - Ingestion and chewing: wood species, treatment, and glue or finish residues.
  - Falls from badly mounted ledges.
  - The brief flags "pets swallowing" as a safety failure mode. This needs supplier documentation that cannot be verified at zero spend.

### 6. Capital at risk
- 500 bundles: FOB $2.5k-6k + freight about $1.7k-4.7k (6.5 CBM LCL) + duty $1k-2.5k = **~$5k-13k**. This is the lowest of the three.

### 7. Selling price and per-order fulfillment
- **Price: $59-69, free shipping.** Basis for that range:
  - Single 10-ledge sets are $39.99-40.99 (REPORTED).
  - The maker's own Etsy bundle is $58.29 (REPORTED).
  - Etsy bundles reach $110+ only for 12+ piece sets.
- **Fulfillment:**
  - Parcel about 14 x 10 x 6 in, about 6 lb dimensional weight.
  - Parcel cost ASSUMED $9-14, plus pick/pack $2-4.
  - **Total: ~$11-18 per order.**
- **Contribution before ad spend at $64:** **~$27-41.** That is at or below the brief's $20-60 CAC band.

---

## Summary table

| Candidate | Unit cost range @MOQ (FOB) | MOQ | Est. landed per unit (incl. freight + duty) | 3PL + shipping per order | Selling price | Capital at risk | Absence result | Defensibility | IP risk | Suggested rank |
|---|---|---|---|---|---|---|---|---|---|---|
| **L1 Matched wood desk set** (box + riser + wood under-desk tray) | $18-35 per set. Riser $7.70-15.20 (OBSERVED/REPORTED); box $4.20-6.80 (REPORTED); wood tray UNKNOWN (ASSUMED $5-10) | 300-500 sets (tiers at 200/500/1,000) | ~$38 / $59 / $84 (low/base/high). Duty 40.8% REPORTED; freight $12.70-34.50 at 0.0475 CBM | ~$18-31 (dimensional-weight parcel about 21 lb) | $139-149 | ~$12k-27k (300 sets) to ~$20k-44k (500 sets) | **Absent as a set** at Target (OBSERVED), Walmart and Amazon (REPORTED). Pieces present and cheap: Target $70 for riser + box. KIRIGEN coordinated family on Amazon | Moderate-low: design language, wood tray (none at retail), brand/content, possible design patent. Easy to copy | Low-moderate (no patents found in a weak search; avoid Oakywood/Grovemade look and names) | **1** |
| **L2 Sprinter VS30 rear-door panels** (pair) | UNKNOWN. ASSUMED $12-30 per pair (textile + honeycomb). Proxies $1.80-6.30 (REPORTED) | 500-1,000 per SKU (REPORTED proxy) | ~$23-61 (duty 41-53%, classification UNKNOWN) | ~$13-22 | $169-189 | ~$12k-30k (1 SKU) to ~$23k-60k (2 SKUs) | **Present:** 7+ specialist brands; Amazon generics (prices UNKNOWN) | Moderate: fit engineering and system ecosystem, but small, shrinking niche and fitment returns | Moderate (competitor trademarks; Mercedes names only as fitment) | **2** |
| **L3 Chinchilla wood furniture bundle** | ASSUMED $5-12 per bundle. Hideout $1-4 @500 (OBSERVED) | ~500 per component | ~$10.50-26.50 (duty 40.8% REPORTED) | ~$11-18 | $59-69 | ~$5k-13k | **Present at parity:** Walmart $39.99 vs Chewy $40.99 (same US maker) | Low: "made in USA" trust gap for China-made chew items; low ticket | Low | **3** |

**Cheapest zero-spend checks that could change the ranking:**
1. L1: find the HTS rate for **Vietnam-origin** bamboo or wood articles. If it is well below 40.8%, landed cost per set drops by about $5-10.
2. L1: run a Google Patents design-patent search for "cable management box" and "monitor stand" filed in the last 10 years.
3. L2: find a public price for any Amazon generic Sprinter panel (price tracker snippet). If generics sit at or below $100, L2's $169-189 price point weakens.
