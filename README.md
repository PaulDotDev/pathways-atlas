# Pathways Atlas
[Public prototype](https://pauldotdev.github.io/pathways-atlas/) for the Education Partnerships Coalition of Minnesota cradle-to-career RFP. Independent concept, not an official EPC or State of Minnesota service. Production Year 1 is intended for authorized EPC members; this public demonstration contains only public aggregate data or explicitly opt-in illustrative records.
## Static release architecture
- `data/indicators.json`: indicator definitions, owners, reporting windows and source links.
- `data/communities.json`: nine candidate coalition footprints and the statewide benchmark. District and neighborhood boundaries are not interchangeable.
- `data/observations.json`: versioned results with geography, scope, subgroup, period, status and release provenance.
- `data/roadmap.json`: staged topics with official context, availability and sequencing rationale.
- `data/schema.json`: machine-readable observation shape.
Run `python3 validate_data.py` before publishing changes. Serve the directory with `python3 -m http.server` for local preview; manifests load via same-origin HTTP.
The Explore view shows source links, chart styles and accessible tables. Executive summaries are deterministic; Data Committee view exposes definitions and manifests. Partner workflows visibly simulate approval and maintenance, and only fictional demo notes saved by a visitor stay in local browser storage. No accounts, student records, credentials, automated agency feeds or database are used. Suppressed results stay blank; an illustrative mask is not a production disclosure control. A production data owner must verify source agreements, denominators, geography, release cadence, and privacy rules.
Manrope and Outfit fonts are included with SIL Open Font License notices.
