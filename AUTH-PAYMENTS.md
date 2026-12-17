# Bulk Barcode Generator — Google login + Waffo payments

Built 2026-12-17, deployed to production (https://bulkbarcodegenerator.work)
in honest setup state: pricing buttons disabled "Coming soon",
sign_in_ready=false, /api/pay/status environment=test, ready=false,
keysBound=false. Code: `site/functions/_lib/api.js`, frontend
`site/assets/app.js`. KV `bulkbarcodegenerator-kv`
(id in `site/wrangler.toml`, binding `BARCODE_KV`). `SESSION_SECRET`
already set as a Pages secret (generated, value nowhere in chat/files).
GA4 G-T6WWGXW56Y, Clarity zugl4taxco.

## Canonical offer (home / pricing / terms / privacy / refund / FAQ aligned)

- Free $0: unlimited preview, export up to 20 barcodes/batch, single
  PNG/SVG, no sign-up needed.
- Pro Monthly $4.99/mo: 5,000 exports/month, ZIP bulk export, thermal
  label presets, saved templates.
- Pro Yearly $39/yr (best value): unlimited exports, ZIP + thermal +
  templates, priority support.
- One Batch $4.99 one-time: one export job up to 20,000 rows
  (ZIP + print PDF), no auto-renewal.
- Auto-renew until cancelled; 14-day full refund. Cancel by email
  hello@bulkbarcodegenerator.work subject "Cancel Pro" >=24h before
  renewal. Reviewer waffotester@gmail.com auto-gets Pro Yearly.
- Export gate is server-side: POST /api/export/authorize counts
  monthly usage / consumes One Batch credits in KV; free >20 and
  thermal presets get explicit 402 upgrade hints, no silent truncation.

## Browser steps still needed (secrets never via chat)

1. Google Cloud Console: create OAuth Web client for
   bulkbarcodegenerator.work. Origin https://bulkbarcodegenerator.work;
   redirect https://bulkbarcodegenerator.work/api/auth/google/callback.
   Put client ID in `site/wrangler.toml` (GOOGLE_CLIENT_ID var), paste
   client secret into Pages secret GOOGLE_CLIENT_SECRET, redeploy,
   verify sign_in_ready=true and a real login shows Free plan header.
2. Waffo: create store "BulkBarcodeGenerator" (personal/individual),
   test mode. Paste test private key into Pages secret
   WAFFO_TEST_PRIVATE_KEY; note store ID (STO_...).
3. Signed in as yufe99@gmail.com, open
   /api/waffo/admin-setup?storeId=STO_xxx — creates Pro monthly $4.99 /
   yearly $39 subscription products + One Batch $4.99 one-time product
   + webhook https://bulkbarcodegenerator.work/api/waffo/webhook
   (10 events). Verify /api/pay/status ready=true, test_mode=true.
4. Owner test checkout (monthly + one-batch, test card), confirm
   /account/ shows plan/expiry/usage/credits, export >20 works,
   thermal preset works, templates save. Fallback /api/pay/reconcile.
5. Only then submit Waffo audit. After approval: WAFFO_PRIVATE_KEY
   (prod) + WAFFO_STORE_ID, flip WAFFO_ENVIRONMENT="prod", redeploy,
   admin-setup again, verify ready=true mode=live and live checkout
   amounts. Test-granted Pro/credits do not carry into prod plan
   (batch credits from test should be cleared for owner if unused).
