# Deploy on Vercel

The Case Service runs on Vercel as one serverless Flask app (`api/index.py`, routed by `vercel.json`).
The tables are created by the app on its first start. Nothing else to run. Deploy the UMS first.

1. Vercel → **Add New → Project** → import `zaidku/LHCMS`. Keep the defaults.
2. In the project: **Storage → Create → Neon (Postgres)** → connect it. Vercel adds `DATABASE_URL` for you.
3. **Settings → Environment Variables**, add:
   - `UMS_URL`: the UMS address, e.g. `https://lhums.vercel.app` (no slash at the end)
   - `JWT_SECRET_KEY`: the same value as in the UMS
   - `SECRET_KEY`: any long random text
4. **Deploy.** Check `https://<your-project>.vercel.app/health` and the API docs at `/docs/`.

Optional: `CORS_ORIGINS` (default: crownflow.app, bench.linkstechnologies.io).
