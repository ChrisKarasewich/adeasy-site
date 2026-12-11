/* worker/index.js: the only server code on adeasy.com.
   Every page and file is served straight from static assets. This script runs only for /api/*
   (see run_worker_first in wrangler.jsonc).

   GET /api/geo  ->  {"country":"CA","region":"QC"}
   The tracking loader in each page's head calls this once per visit to decide whether the
   visitor is in Quebec, where Law 25 requires opt-in consent before analytics and visitor
   identification load. Nothing is logged or stored. */
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/geo") {
      const cf = request.cf || {};
      return new Response(JSON.stringify({ country: cf.country || null, region: cf.regionCode || null }), {
        headers: { "content-type": "application/json; charset=utf-8", "cache-control": "private, no-store" },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
