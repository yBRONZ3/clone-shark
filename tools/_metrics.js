() => {
  const q = (s) => document.querySelector(s);
  const qa = (s) => Array.from(document.querySelectorAll(s));
  const card = q('[class*="rounded"][class*="border"][class*="bg-"]') || qa('div').find(d => { const c=getComputedStyle(d); return c.borderRadius!=='0px' && c.borderWidth!=='0px' && d.getBoundingClientRect().width>200 && d.getBoundingClientRect().height>80; });
  const textMuted = qa('p,span').find(el => { const c=getComputedStyle(el).color; return c.includes('163, 163, 163') || c.includes('161, 161, 170') || c.includes('rgba(255, 255, 255, 0.6)') || c.includes('rgba(255, 255, 255, 0.5)'); });
  const pick = (el) => { if(!el) return null; const cs=getComputedStyle(el); const r=el.getBoundingClientRect(); return {tag:el.tagName.toLowerCase(), classes:(el.className&&el.className.toString().slice(0,180))||'', bg:cs.backgroundColor, color:cs.color, borderColor:cs.borderColor, borderWidth:cs.borderWidth, borderRadius:cs.borderRadius, boxShadow:cs.boxShadow, padding:cs.padding, fontSize:cs.fontSize, fontWeight:cs.fontWeight, lineHeight:cs.lineHeight, rect:{w:Math.round(r.width),h:Math.round(r.height),x:Math.round(r.left),y:Math.round(r.top)}}; };
  const root = getComputedStyle(document.documentElement);
  const vars = {};
  ['--faixa-suporte','--background','--foreground','--card','--card-foreground','--primary','--primary-foreground','--muted','--muted-foreground','--border','--input','--ring','--radius','--sidebar-background','--sidebar-foreground'].forEach(name => { const v=root.getPropertyValue(name).trim(); if(v) vars[name]=v; });
  const sizes = Array.from(new Set(qa('h1,h2,h3,h4,p,span,button,a,label,div').slice(0,300).map(e=>getComputedStyle(e).fontSize))).sort((a,b)=>parseFloat(a)-parseFloat(b));
  const radii = Array.from(new Set(qa('div,button,input,span').slice(0,300).map(e=>getComputedStyle(e).borderRadius).filter(x=>x&&x!=='0px'))).slice(0,20);
  const colors = {};
  const sample = (name, el, prop) => { if(!el) return; colors[name]=getComputedStyle(el)[prop]; };
  sample('bodyBg', document.body, 'backgroundColor');
  sample('bodyText', document.body, 'color');
  const sidebar = q('aside');
  sample('sidebarBg', sidebar, 'backgroundColor');
  sample('sidebarBorder', sidebar, 'borderRightColor');
  const header = q('header');
  sample('headerBg', header, 'backgroundColor');
  const muted = textMuted;
  sample('mutedText', muted, 'color');
  return {vars, card:pick(card), fontSizes:sizes, radii, colors, bodyFont:getComputedStyle(document.body).fontFamily};
}
