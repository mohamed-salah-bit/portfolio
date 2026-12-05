// Finishes GitHub sign-in and hands the token to the editor window.
export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  const code = url.searchParams.get('code');
  const state = url.searchParams.get('state');
  const cookie = request.headers.get('Cookie') || '';
  const saved = (cookie.match(/oauth_state=([^;]+)/) || [])[1];
  let status = 'error', content = { message: 'Sign-in failed' };
  if (code && state && state === saved) {
    const r = await fetch('https://github.com/login/oauth/access_token', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({
        client_id: env.GITHUB_CLIENT_ID,
        client_secret: env.GITHUB_CLIENT_SECRET,
        code,
        redirect_uri: url.origin + '/api/callback',
      }),
    });
    const j = await r.json();
    if (j.access_token) { status = 'success'; content = { token: j.access_token, provider: 'github' }; }
  }
  const msg = `authorization:github:${status}:${JSON.stringify(content)}`;
  const html = `<!doctype html><body><script>
(function(){
  function receive(e){
    window.opener.postMessage(${JSON.stringify(msg)}, e.origin);
    window.removeEventListener('message', receive, false);
    window.close();
  }
  window.addEventListener('message', receive, false);
  window.opener.postMessage('authorizing:github', '*');
})();
</script></body>`;
  return new Response(html, {
    headers: { 'Content-Type': 'text/html;charset=UTF-8', 'Set-Cookie': 'oauth_state=; Path=/api; Max-Age=0' },
  });
}
