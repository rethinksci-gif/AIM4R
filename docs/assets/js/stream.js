(async () => {
  const files = ['research-stream','weekly-brief','research-questions','institutions','source-health'];
  const data = await Promise.all(files.map(async f => (await fetch(f+'.json')).json()));
  const [{records,targets},{issues,watch},{questions},{institutions},health] = data;
  const byId = new Map(records.map(r=>[r.id,r]));
  const age = r => (Date.parse(health.generated.slice(0,10))-Date.parse(r.date))/86400000;
  function add(parent,tag,text='',attrs={}) {
    const e=document.createElement(tag);
    e.textContent=text;
    for(const [k,v] of Object.entries(attrs)) e.setAttribute(k,v);
    parent.append(e);
    return e;
  }
  function link(p,text,url){
    if(/^https?:\/\//i.test(url)) add(p,'a',text,{href:url,rel:'noopener noreferrer'});
  }
  for(const root of document.querySelectorAll('.lab')){
    const lang=root.closest('[lang]').lang, zh=lang==='zh', t=(a,b)=>zh?a:b;
    const topic=k=>zh?({materials:'材料智能',physical:'物理 AI',manufacturing:'智能制造',science:'科学发现',economics:'产业经济',people:'人与组织',circularity:'循环与系统设计'})[k]||k:k;
    const vocab={'abstract':'摘要','official summary':'官方摘要','partial text':'部分原文','full text':'全文','preprint':'预印本','expert opinion':'专家观点','forecast':'预测','insufficient evidence':'证据不足','Unknown':'成熟度待核实','N/A':'不适用','industrial self-report':'企业自报','institution-reported comparison':'机构报告的对照结果'};
    const tabs=t(['研究流','洞见','研究问题','机构','趋势','来源状态'],['Research stream','Insights','Questions','Institutions','Trends','Source health']);
    root.replaceChildren();
    const sources=Object.entries(health.sources);
    const rail=document.getElementById('cases-'+lang);
    const healthNote=add(rail,'div','',{class:'health-note'});
    const failed=sources.filter(([,h])=>h.failures).length;
    add(healthNote,'small',t('更新于','Generated')+' '+health.generated.slice(0,16).replace('T',' ')+' Stockholm');
    add(healthNote,'small',(sources.length-failed)+' / '+sources.length+t(' 项检查成功',' checks successful'),{class:failed?'partial':'ok'});
    const nav=add(root,'nav','',{'aria-label':t('研究浏览','Explore research')}),main=add(root,'div');
    const button=(p,label,fn)=>{const b=add(p,'button',label,{type:'button'});b.onclick=fn;return b};
    const citation=(p,r)=>{if(r)link(add(p,'p'),r.title+' ↗',r.url)};
    let lastTab=0;
    const values={};
    const initialTopic=new URLSearchParams(location.search).get('pillar');
    if(initialTopic&&records.some(r=>r.pillar===initialTopic))values.pillar=initialTopic;
    function rememberTopic(){
      const url=new URL(location.href);
      if(values.pillar)url.searchParams.set('pillar',values.pillar);
      else url.searchParams.delete('pillar');
      history.replaceState(null,'',url);
    }
    const open=(i,filter={})=>{
      lastTab=i;
      main.replaceChildren();
      Array.from(nav.children).forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
      if(i===0){
        const controls=add(main,'div','',{class:'controls'});
        const input=add(controls,'input','',{type:'search',placeholder:t('检索标题、作者、摘要','Search title, author or summary'),'aria-label':tabs[0]});
        const dropdown=(label,items)=>{
          const s=add(controls,'select','',{'aria-label':label});
          for(const [v,k] of items)add(s,'option',k,{value:v});
          return s;
        };
        const days=dropdown(t('日期','Window'),[['0',t('全部日期','All dates')],...[7,30,90].map(d=>[d,d+t(' 天',' days')])]);
        const order=dropdown(t('排序','Sort'),[['date',t('最新发表','Latest')],['score',t('相关度','Relevance')],['quality',t('证据评分','Evidence')],['level',t('成熟度','Maturity')]]);
        const filters={};
        const fields=t(['方向','机构','内容类型','证据','成熟度','应用领域','原文语言'],['Pillar','Institution','Content type','Evidence type','Maturity','Domain','Language']);
        ['pillar','institution','type','evidence','maturity','domains','language'].forEach((k,j)=>{
          const values=[...new Set(records.flatMap(r=>r[k]).filter(Boolean))].sort();
          filters[k]=dropdown(fields[j],[['',fields[j]],...values.map(v=>[v,topic(v)])]);
          if(filter[k])filters[k].value=filter[k];
        });
        const more=add(controls,'div','',{class:'extras',hidden:''});
        for(const [k,s] of Object.entries(filters))if(k!=='pillar')more.append(s);
        const toggle=button(controls,t('筛选','Filters'),()=>{
          more.hidden=!more.hidden;
          toggle.setAttribute('aria-expanded',String(!more.hidden));render();
        });
        toggle.setAttribute('aria-expanded','false');
        controls.append(more);
        const controlsByName={input,days,order,...filters};
        for(const [k,v] of Object.entries(controlsByName))v.value=filter[k]??values[k]??v.value;
        const status=add(main,'p','',{role:'status'}), list=add(main,'div');
        let limit=15;
        function render(){
          for(const [k,v] of Object.entries(controlsByName))values[k]=v.value;
          list.replaceChildren();
          const group=records.filter(r=>(!+days.value||age(r)<+days.value)&&[r.title,r.summary,r.authors,r.source,r.date,r.analysis?.[lang],topic(r.pillar),r.domains,r.venue,r.doi].join(' ').toLowerCase().includes(input.value.toLowerCase().trim())&&Object.entries(filters).every(([k,s])=>!s.value||[r[k]].flat().includes(s.value)));
          const value=r=>({quality:r.scores.evidence,level:/^M\d/.test(r.maturity)?+r.maturity[1]:-1,score:r.score,date:Date.parse(r.date)})[order.value];
          group.sort((a,b)=>value(b)-value(a));
          const count=Object.values(filters).filter(s=>s.value&&s!==filters.pillar).length;
          toggle.textContent=t('筛选','Filters')+(count?' ('+count+')':'')+(more.hidden?' ＋':' −');
          status.replaceChildren();
          add(status,'span',group.length+t(' 条记录 · 摘录未经独立核验',' records · Extracts not independently verified'));
          if(count||filters.pillar.value||input.value||+days.value||order.value!=='date'){
            button(status,t('重置','Reset'),()=>{for(const k in values)delete values[k];rememberTopic();open(0);main.querySelector('input').focus()});
          }
          if(!group.length)add(list,'p',t('未找到匹配结果，请调整关键词或筛选条件。','No results. Try another term or clear filters.'));

          for(const r of group.slice(0,limit)){
            const a=add(list,'article');
            const meta=add(a,'small');
            add(meta,'b',topic(r.pillar));
            add(meta,'time',r.date);
            add(meta,'span',r.venue||r.source.split(' · ')[0]);
            link(add(a,'h3'),(r.analysis?.[lang][0]||r.title)+' ↗',r.url);
            add(a,'p',r.analysis?.[lang][9]||r.summary);
            const d=add(a,'details');

            add(d,'summary',[r.evidence,r.access,r.maturity].map(v=>zh?vocab[v]||v:v).join(' · '));
            if(r.analysis)add(d,'p',r.title);
            add(d,'p',r.type+' · '+t('相关度','Relevance')+' '+r.score);
            add(d,'p',r.authors.join(', ')+(r.event_date?' · '+r.event_date:''));
            add(d,'p',r.reason);
            if(r.analysis) add(d,'p',r.analysis[lang][3]+' '+r.analysis[lang][4]);
            add(d,'small',Object.entries(r.scores).map(([k,v])=>k+' '+(v??'—')+' ('+r.explanations[k]+')').join(' · '));
            for(const url of r.related)link(add(d,'p'),url,url);
            if(r.analysis)button(d,r.analysis.question,()=>open(2,{id:r.analysis.question}));
          }
          if(limit<group.length)button(list,t('显示更多','Show more'),()=>{limit+=15;render()});
        }
        controls.oninput=e=>{limit=15;render();if(e.target===filters.pillar)rememberTopic()};render();
      }
      if(i===1){
        add(main,'small',t('自动辅助综合 · 来源见各期','AI-assisted editorial synthesis · Sources below'));
        for(const item of watch||[]){
          const d=add(main,'details');add(d,'summary',item.date+' · '+item.status);
          item.ids.forEach(id=>citation(d,byId.get(id)));
        }
        for(const issue of issues){
          const a=add(main,'article');add(a,'h2',issue.date);
          issue.summary[lang].forEach((s,j)=>{add(a,'h3',t(['变化','交集','分歧','缺口','条件情景','下一步'],['Change','Convergence','Disagreement','Gaps','Scenario','Next'])[j]);add(a,'p',s)});
          issue.ids.forEach(id=>citation(a,byId.get(id)));
        }
      }
      if(i===2){
        for(const [id,q] of Object.entries(questions).sort(([a],[b])=>Number(b===filter.id)-Number(a===filter.id))){
          const a=add(main,'article');add(a,'h3',id+' · '+q[lang]);
          for(const review of [...q.reviews].reverse()){
            add(a,'small',review.date+t(' · 解读 / 不确定性 / 建议',' · Reading / uncertainty / test'));
            review[lang].forEach(s=>add(a,'p',s));
          }
          q.related.forEach(k=>citation(a,byId.get(k)));
          const d=add(a,'details');add(d,'summary',t('同领域线索，尚未判定支持或反驳','Domain leads · evidence direction unassessed'));
          q.candidates.forEach(k=>citation(d,byId.get(k)));
        }
      }
      if(i===3)for(const [name,v] of Object.entries(institutions))button(add(main,'p'),name+' · '+v.mode+' · '+v.ids.length,()=>open(0,{institution:name}));
      if(i===4){
        add(main,'p',t('仅统计本站样本。新增来源和回填会改变分布，不能据此推断全球趋势。','Site sample only. Backfills and changing sources affect counts. No global trend implied.'));
        for(const n of [30,90,56]){
          const g=n===56 ? issues.filter(i=>age(i)<56).flatMap(i=>i.snapshot) : records.filter(r=>age(r)<n);
          add(main,'h3',n+t(' 天',' days')+' / '+g.length+(n===56?t(' 条周刊精选',' weekly picks'):''));
          const box=add(main,'div','',{class:'counts'});
          for(const k of (n===56?['pillar']:['pillar','evidence','maturity','critical','question'])){
            const b=add(box,'section');const title=({pillar:t('研究方向','Pillars'),evidence:t('证据类型','Evidence'),maturity:t('成熟度','Maturity'),critical:t('约束关键词','Constraint keywords'),question:t('关联问题','Linked questions')})[k];
            add(b,'strong',title+(n===56?t(' · 条数 / 目标占比',' · count / target share'):''));
            const counts={};
            for(const r of g){
              const key=k==='critical'?r.explanations.critical:k==='question'?r.analysis?.question:r[k];
              if(key&&key!=='no direct signal')counts[key]=(counts[key]||0)+1;
            }
            if(n===56)for(const key of Object.keys(targets))counts[key]??=0;
            for(const [key,count] of Object.entries(counts).sort((a,b)=>b[1]-a[1])){
              const row=add(b,'p',zh?vocab[key]||topic(key):key);
              add(row,'b',count+(n===56?' / '+targets[key]+'%':''));
              if(g.length&&n!==56)row.style.setProperty('--share',100*count/g.length+'%');
            }
          }
        }
      }
      if(i===5){
        const stats=health.stages;
        add(main,'h3',failed+t(' 项检查失败',' failed checks'));
        add(main,'p',stats.window+t(' 条窗口内记录',' in window')+' · '+stats.unique+t(' 条去重记录',' unique')+' · '+stats.qualified_unique+t(' 条通过筛选',' qualified'));
        for(const [name,h] of [...sources].sort((a,b)=>b[1].failures-a[1].failures)){
          const a=add(main,'article','',{class:'source-row'});
          link(a,name,h.url);
          const status={'checked':'已检查','collection failed':'采集失败','parsing failed':'解析失败','no new articles':'没有新增','no qualifying articles':'没有符合条件的文章'};
          add(a,'b',(zh?status[h.status]||h.status:h.status)+(h.error?' · '+h.error:''),{class:h.failures?'partial':'ok'});
          if(h.last_success)add(a,'small',t('上次成功 ','Last success ')+h.last_success.slice(0,16).replace('T',' '));
        }
        add(add(main,'p'),'a','Markdown',{href:'research-stream.md'});
        files.forEach(f=>add(add(main,'p'),'a',f+'.json',{href:f+'.json'}));
      }
    };
    function focusSearch(){
      if(root.closest('[hidden]'))return;
      if(lastTab!==0)open(0);
      main.querySelector('input').focus();
    }
    document.querySelector('.find').addEventListener('click',e=>{e.preventDefault();focusSearch()});
    document.querySelector('button[data-lang="'+(zh?'en':'zh')+'"]').addEventListener('click',()=>{
      if(root.closest("[hidden]"))return;
      const other=document.getElementById('lab-'+(zh?'en':'zh'));
      other.dispatchEvent(new CustomEvent('syncView',{detail:{lastTab,values}}));
    },true);
    root.addEventListener('syncView',({detail})=>{for(const key in values)delete values[key];Object.assign(values,detail.values);open(detail.lastTab)});
    tabs.forEach((s,i)=>button(nav,s,()=>open(i)));
    const now=issues[0]?.snapshot||[];
    const leads=add(root,'details');
    leads.open=window.matchMedia('(min-width:1041px)').matches;
    add(leads,'summary',t('本期研究问题','Questions in this issue'));
    for(const id of new Set(now.map(row=>row.analysis.question))){
      button(add(leads,'p'),id+' · '+questions[id][lang],()=>{open(2,{id});nav.scrollIntoView()});
    }
    rail.insertBefore(leads,healthNote);
    button(healthNote,t('查看来源状态 →','Source health →'),()=>{open(5);nav.scrollIntoView()});
    open(0);
    if(location.hash==='#search')focusSearch();
  }
})().catch(()=>console.warn('AIM4R index unavailable. See editions.'));
