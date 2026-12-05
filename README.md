
## Editor (/admin)
Decap CMS edits the JSON files in content/ and uploads images to static/uploads/. Each save is a commit to main, and Cloudflare Pages rebuilds the site.
Sign-in uses a GitHub OAuth app through functions/api/auth.js and callback.js. Cloudflare Pages needs two environment variables: GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET.
