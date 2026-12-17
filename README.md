# Pathways Atlas

Independent, synthetic-only cradle-to-career concept. The public [demo](https://pauldotdev.github.io/pathways-atlas/) has four views: school comparisons, a local CSV validation lab, an AWS migration simulator, and an EPC pilot and handoff guide. No real student records, credentials, telemetry, or live AWS connections are included.

Northfield High School and Rochester John Marshall High School are proposed pilot candidates, not participating schools. All values shown apply to fictional school labels only. Production data must be approved and disclosure-controlled upstream, including secondary suppression. The demo deliberately does not reproduce production disclosure controls.

Run locally by opening `index.html`. The site is self-contained; the Manrope and Outfit web fonts are embedded with accompanying SIL Open Font License notices. The production flow described is proposed, not provisioned: EventBridge → S3 → Step Functions/Python → RDS PostgreSQL → read-only API. Use the handoff section to download a sample CSV and operational checklist.
