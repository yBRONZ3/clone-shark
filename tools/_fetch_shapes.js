async () => {
  const safe = async (url) => {
    try {
      const r = await fetch(url, {credentials:'include'});
      const ct = r.headers.get('content-type')||'';
      const text = await r.text();
      let body = text;
      try { body = JSON.parse(text); } catch {}
      return {url, status:r.status, contentType:ct, body};
    } catch(e) { return {url, error:String(e)}; }
  };
  const [dashboard, members, activity] = await Promise.all([
    safe('/api/dashboard'),
    safe('/api/team/members'),
    safe('/api/team/activity')
  ]);
  return {dashboard, members, activity};
}
