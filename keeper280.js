 if(pure){
  // Keep formation status in the arena; advice is available only on demand.
  if(hint)hint.remove();
  const all=strip.querySelector('.f99all');if(all)all.onclick=()=>f86Dialog(f99PowerHTML(f183Active(v.me.board,v.settings.shapes)));
  const keeper=root.querySelector('.f86shop>.f86keeper');if(!keeper)return;
  const btn=document.createElement('button');btn.type='button';btn.className='p280-keeper';btn.setAttribute('aria-label','Shopkeeper: Coach and Build Paths');btn.title='Coach and Build Paths';
  for(const el of [...keeper.children])if(el.matches('svg,b'))btn.append(el);
  const label=document.createElement('small');label.textContent='Advice';btn.append(label);keeper.prepend(btn);
  function showCoach(){const view=f86View();if(view?.phase!=='recruit')return;const h=oldHint(view.me);const panel=f86Dialog('<h3>Shopkeeper advice</h3><p>Optional coaching for your current army.</p><div class="p280-advice"><h4>Next recruit</h4><p>'+esc(h.text||'No specific recruit recommended.')+'</p>'+(h.alternatives||[]).map(t=>'<p>'+esc(t)+'</p>').join('')+'</div><div class="p218-tools p280-tools"></div><small>Coach toggles shop highlights. Build Paths are always available.</small>');if(!panel)return;panel.classList.add('p280-dialog');const tools=panel.querySelector('.p280-tools');const toggle=toggleButton(false),action=toggle.onclick;toggle.onclick=()=>{action();f77Render();showCoach();};tools.append(toggle);const pathsBtn=document.createElement('button');pathsBtn.type='button';pathsBtn.textContent='Build Paths';pathsBtn.onclick=()=>{const paths=window.p218Test.showPaths();if(!paths)return;paths.classList.add('p280-dialog');const back=document.createElement('button');back.type='button';back.textContent='← Shopkeeper';back.onclick=showCoach;paths.querySelector('.f86dialog').insertBefore(back,paths.querySelector('.f86dialog').children[1]);};tools.append(pathsBtn);}
  btn.onclick=showCoach;return;
 }
