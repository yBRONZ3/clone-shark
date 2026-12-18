() => {
  const tabs = Array.from(document.querySelectorAll('[role="tab"]')).map(t => ({text:t.textContent.trim(), selected:t.getAttribute('aria-selected')}));
  const headings = Array.from(document.querySelectorAll('h1,h2,h3,h4')).map(h=>({tag:h.tagName.toLowerCase(), text:h.textContent.trim().replace(/\s+/g,' ').slice(0,140)}));
  const buttons = Array.from(document.querySelectorAll('button')).filter(b=>b.offsetParent!==null).map(b=>b.textContent.trim().replace(/\s+/g,' ').slice(0,90)).filter(Boolean).slice(0,70);
  const labels = Array.from(document.querySelectorAll('label')).map(l=>l.textContent.trim().replace(/\s+/g,' ').slice(0,80)).slice(0,40);
  const inputs = Array.from(document.querySelectorAll('input,textarea,select')).slice(0,40).map(i=>({tag:i.tagName.toLowerCase(), type:i.type||'', name:i.name||'', placeholder:i.placeholder||'', aria:i.getAttribute('aria-label')||'', value:(i.type==='password'?'[REDACTED]':(i.value||'').slice(0,40))}));
  const text = document.body.innerText.slice(0,2500);
  return {url:location.href, title:document.title, tabs, headings: headings.slice(0,30), buttons, labels, inputs, text};
}
