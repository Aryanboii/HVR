# Deploy on Vercel (10 minutes)

1. **GitHub**: create a new repo (or reuse `A1_FInal`) and push this whole folder (`public/`, `api/`, `vercel.json`, `package.json`, `supabase.sql`, `tools/`).
2. **Vercel**: https://vercel.com/new → Import the repo.
   - Framework preset: **Other**
   - Build command: *(leave empty)* · Output directory: `public` (already set in `vercel.json`)
3. **Environment variables** (Project → Settings → Environment Variables), copy from `.env.example`:
   - `SUPABASE_URL`, `SUPABASE_SERVICE_KEY` (run `supabase.sql` once in the Supabase SQL editor)
   - `CRM_USER`, `CRM_PASS` (change the password!), `SESSION_SECRET`
   - `SITE_URL` = your final domain, optionally `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `RESEND_API_KEY`, `LEAD_EMAIL_TO`
4. **Deploy**. Test: open the site, submit the enquiry form, then log in at `/crm` and check the lead.
5. **Domain**: Project → Settings → Domains → add your domain and set the DNS records Vercel shows.
   If the domain is not `www.a1infratech.in`, edit `SITE` at the top of `tools/build_hvr.py`, run `python3 tools/build_hvr.py`, commit and push.
6. **After going live**: submit `/sitemap.xml` in Google Search Console, create the Google Business Profile, add the RERA number and phone/WhatsApp (`<body data-wa="91XXXXXXXXXX">` is set in `build_hvr.py`).
