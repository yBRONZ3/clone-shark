() => {
  const qa = (s) => Array.from(document.querySelectorAll(s));
  const grid = qa('div').find(d => { const c=getComputedStyle(d); return c.display==='grid' && d.getBoundingClientRect().width>500; });
  const primary = qa('button,a').find(b => { const c=getComputedStyle(b); const bg=c.backgroundColor; return (bg.includes('239, 68, 68') || bg.includes('249, 115, 22') || bg.includes('234, 88, 12') || bg.includes('59, 130, 246') || bg.includes('16, 185, 129')) && c.color!=='rgb(0, 0, 0)'; });
  const green = qa('*').find(e=>{ const c=getComputedStyle(e).color; return c==='rgb(34, 197, 94)' || c==='rgb(74, 222, 128)'; });
  const orange = qa('*').find(e=>{ const c=getComputedStyle(e).color; return c.includes('249, 115, 22') || c.includes('251, 146, 60)'); });
  const pick = (el) => { if(!el) return null; const cs=getComputedStyle(el); const r=el.getBoundingClientRect(); return {tag:el.tagName.toLowerCase(), text:(el.innerText||'').trim().slice(0,40), classes:(el.className&&el.className.toString().slice(0,140))||'', bg:cs.backgroundColor, color:cs.color, borderColor:cs.borderColor, borderRadius:cs.borderRadius, fontSize:cs.fontSize, fontWeight:cs.fontWeight, padding:cs.padding, gap:cs.gap, display:cs.display, gridTemplateColumns:cs.gridTemplateColumns, rect:{w:Math.round(r.width),h:Math.round(r.height)}}; };
  // look for container with max-width
  const maxW = qa('div,main,section').filter(d=>{ const mw=getComputedStyle(d).maxWidth; return mw && mw!=='none' && mw!=='0px'; }).slice(0,6).map(d=>{ const cs=getComputedStyle(d); const r=d.getBoundingClientRect(); return {tag:d.tagName.toLowerCase(), classes:(d.className&&d.className.toString().slice(0,120))||'', maxWidth:cs.maxWidth, width:Math.round(r.width), padding:cs.padding}; });
  return {grid:pick(grid), primary:pick(primary), green:pick(green), orange:pick(orange), maxWidthCandidates:maxW};
}
