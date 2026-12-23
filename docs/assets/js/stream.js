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
    const tabs=t(['研究流','洞见','研究问题','机构','趋势','来源状态'],['Research stream','Insights','Questions','Institutions','Trends','Source health']);
    root.replaceChildren();
    const sources=Object.entries(health.sources);
    add(root,'small',t('最近生成','Generated')+' · '+health.generated.slice(0,16).replace('T',' ')+' Stockholm · '+sources.filter(([,h])=>!h.failures).length+'/'+sources.length+t(' 项检查成功',' checks successful'));
    const nav=add(root,'nav'),main=add(root,'div');
    const button=(p,label,fn)=>{const b=add(p,'button',label,{type:'button'});b.onclick=fn;return b};
    const citation=(p,r)=>{if(r)link(add(p,'p'),r.title+' ↗',r.url)};
    const open=(i,filter={})=>{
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
        const status=add(main,'p','',{role:'status'}), list=add(main,'div');
        let limit=15;
        function render(){
          list.replaceChildren();
          const group=records.filter(r=>(!+days.value||age(r)<+days.value)&&[r.title,r.summary,r.authors,r.source,r.date,r.analysis?.[lang],r.domains,r.venue,r.doi].join(' ').toLowerCase().includes(input.value.toLowerCase().trim())&&Object.entries(filters).every(([k,s])=>!s.value||[r[k]].flat().includes(s.value)));
          const value=r=>({quality:r.scores.evidence,level:/^M\d/.test(r.maturity)?+r.maturity[1]:-1,score:r.score,date:Date.parse(r.date)})[order.value];
          group.sort((a,b)=>value(b)-value(a));
          status.textContent=group.length+t(' 条记录 · 原文摘录或索引说明，非独立核验',' records · Source extracts or index notes, independently unverified');
          for(const r of group.slice(0,limit)){
            const a=add(list,'article');
            add(a,'small',[r.date,topic(r.pillar),r.venue||r.source,r.type].join('   /   '));
            link(add(a,'h3'),r.title+' ↗',r.url);
            add(a,'p',r.analysis?.[lang][9]||r.summary);
            const d=add(a,'details');
            add(d,'summary',[r.evidence,r.access,r.maturity,r.score].join(' · '));
            add(d,'p',r.authors.join(', ')+(r.event_date?' · '+r.event_date:''));
            add(d,'p',r.reason);
            if(r.analysis) add(d,'p',r.analysis[lang][3]+' '+r.analysis[lang][4]);
            add(d,'small',Object.entries(r.scores).map(([k,v])=>k+' '+(v??'—')+' ('+r.explanations[k]+')').join(' · '));
            for(const url of r.related)link(add(d,'p'),url,url);
            if(r.analysis)button(d,r.analysis.question,()=>open(2,{id:r.analysis.question}));
          }
          if(limit<group.length)button(list,t('显示更多','Show more'),()=>{limit+=15;render()});
        }
        controls.oninput=()=>{limit=15;render()};render();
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
            const b=add(box,'section');add(b,'strong',k+(n===56?t(' · 样本 / 目标',' · sample / target'):''));
            const counts={};
            for(const r of g){
              const key=k==='critical'?r.explanations.critical:k==='question'?r.analysis?.question:r[k];
              if(key&&key!=='no direct signal')counts[key]=(counts[key]||0)+1;
            }
            if(n===56)for(const key of Object.keys(targets))counts[key]??=0;
            for(const [key,count] of Object.entries(counts))add(add(b,'p',topic(key)),'b',count+(n===56?' / '+targets[key]+'%':''));
          }
        }
      }
      if(i===5){
        add(main,'p',Object.entries(health.stages).map(([k,v])=>k+' '+v).join(' · '));
        for(const [name,h] of sources){
          const a=add(main,'article');link(a,name,h.url);add(a,'p',[h.status,h.error,h.counts?.qualified,h.last_success].filter(x=>x!=null).join(' · '));
        }
        add(add(main,'p'),'a','Markdown',{href:'research-stream.md'});
        files.forEach(f=>add(add(main,'p'),'a',f+'.json',{href:f+'.json'}));
      }
    };
    tabs.forEach((s,i)=>button(nav,s,()=>open(i)));
    const now=issues[0]?.snapshot||[];
    const leads=add(root,'details');
    add(leads,'summary',t('本期研究问题','Questions in this issue'));
    for(const id of new Set(now.map(row=>row.analysis.question))){
      button(add(leads,'p'),id+' · '+questions[id][lang],()=>{open(2,{id});nav.scrollIntoView()});
    }
    root.insertBefore(leads,main);
    open(0);
  }
})().catch(()=>console.warn('AIM4R index unavailable. See editions.'));
