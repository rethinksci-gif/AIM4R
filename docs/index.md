---
layout: default
page_kind: home
lang: zh-CN
title: AIM4R · AI、材料与物理世界
description: AI, Materials & the Physical World · RethinkSciLab
---

{% assign languages = 'zh,en' | split: ',' %}
{% assign radar_runs = site.data.aim4r_history.runs %}
{% for language in languages %}
{% assign posts = site.posts | where: 'lang', language %}
{% assign editions = posts | where: 'edition', 'research-radar' %}
{% assign latest = editions | first %}
<div class="digest-language" id="lang-{{ language }}" lang="{{ language }}">
  {% assign zh = false %}{% if language == 'zh' %}{% assign zh = true %}{% endif %}
  <section class="lead-story">
    {% assign path = '/notes/batch-' | append: language | append: '.html' | relative_url %}
    <div class="lead-copy">
      <div class="kicker">{% if zh %}专题文章　/　材料智能{% else %}Feature　/　Materials intelligence{% endif %}</div>
      <h1><a href="{{ path }}">{% if zh %}换一批原料，<br>模型还准吗？{% else %}New batch, same accuracy?{% endif %}</a></h1>
      <p>{% if zh %}同一组再生骨料混凝土数据，从随机划分改为留出整篇文献，预测误差从 3.55 MPa 升到 7.63 MPa。这对再生塑料的来料验收意味着什么？{% else %}Holding out entire publications instead of random records raised error on a recycled concrete dataset from 3.55 to 7.63 MPa. What can that teach a buyer testing recycled plastics?{% endif %}</p>
      <a class="read-feature" href="{{ path }}">{% if zh %}阅读专题{% else %}Read the feature{% endif %} <span>→</span></a>
    </div>
    <figure>
      <a href="{{ path }}" tabindex="-1" aria-hidden="true"><img src="{{ '/assets/batch-1280.webp' | relative_url }}" srcset="{{ '/assets/batch-640.webp' | relative_url }} 640w, {{ '/assets/batch-1280.webp' | relative_url }} 1280w" sizes="(max-width:740px) 92vw, (max-width:1250px) 47vw, 600px" width="1280" height="853" fetchpriority="high" alt=""></a>
      <figcaption>{% if zh %}AI 生成概念图{% else %}AI-generated illustration{% endif %}</figcaption>
    </figure>
  </section>
  <div class="journal-grid">
    <section class="brief-list" id="brief-{{ language }}">
      <div class="section-top">
        <h2>{% if zh %}研究周刊{% else %}Weekly brief{% endif %}</h2>
        {% if latest %}<time datetime="{{ latest.date | date_to_xmlschema }}">{{ latest.date | date: '%Y.%m.%d' }}</time>
        <a class="full-brief" href="{{ latest.url | relative_url }}">{% if zh %}全部 {{ latest.picks_count }} 篇{% else %}All {{ latest.picks_count }} picks{% endif %} →</a>{% endif %}
      </div>
      <ol class="highlights">
        {% for pick in latest.picks limit:3 %}
        {% assign entry = site.data.headlines[pick.url] %}
        <li><a href="{{ latest.url | relative_url }}#{{ pick.anchor }}">
          <span class="number">0{{ forloop.index }}</span>
          <div>
            {% if entry %}<small>{{ entry.topic[language] | escape }}</small>{% elsif pick.pillar %}<small>{{ pick.pillar | escape }}</small>{% endif %}
            <h3>{{ entry[language] | default: pick.question | default: pick.title | escape }}</h3>
            {% if pick.why %}<p>{{ entry.dek[language] | default: pick.why | escape }}</p>{% endif %}
          </div>
        </a></li>
        {% else %}<li>{% if zh %}本期暂无精选{% else %}No selections yet{% endif %}</li>{% endfor %}
      </ol>
      <a class="past" href="{{ '/archive.html' | relative_url }}">{% if zh %}往期周刊{% else %}Past issues{% endif %} →</a>
    </section>
    <aside class="series" id="cases-{{ language }}">
      <h2>{% if zh %}工程笔记{% else %}Engineering notes{% endif %}</h2>
      {% for entry in site.data.cases %}{% assign copy = entry[language] %}
      <a href="{{ '/notes/' | append: entry.slug | append: '-' | append: language | append: '.html' | relative_url }}">
        {% include sketch.html name=entry.slug %}
        <div><small>{{ entry.question }}　/　{% case entry.slug %}{% when 'batch' %}{% if zh %}模型验证{% else %}Validation{% endif %}{% when 'carryover' %}{% if zh %}聚合物加工{% else %}Polymers{% endif %}{% when 'recovery' %}{% if zh %}工业机器人{% else %}Robotics{% endif %}{% endcase %}</small>
        <strong>{{ copy.title | escape }}</strong></div>
      </a>
      {% endfor %}
      <a class="explore" href="{{ '/library.html' | relative_url }}">{% if zh %}浏览研究库{% else %}Explore the library{% endif %} →</a>
    </aside>
  </div>
  <nav class="browse" aria-label="{% if zh %}按研究方向浏览{% else %}Browse by topic{% endif %}">
    {% assign keys = 'materials,physical,manufacturing,science,economics,people,circularity' | split: ',' %}
    {% if zh %}{% assign topics = '材料智能,物理 AI,智能制造,科学发现,产业经济,人与组织,循环与系统设计' | split: ',' %}
    {% else %}{% assign topics = 'Materials,Physical AI,Manufacturing,Science,Economics,People,Circularity' | split: ',' %}{% endif %}
    <strong>{% if zh %}研究方向{% else %}Topics{% endif %}</strong>
    {% for key in keys %}<a href="{{ '/library.html' | relative_url }}?pillar={{ key }}">{{ topics[forloop.index0] }}</a>{% endfor %}
  </nav>
  <section class="about-journal">
    <h2>{% if zh %}AI、材料与物理世界{% else %}AI, Materials &amp; the Physical World{% endif %}</h2>
    <p>{% if zh %}AIM4R 是 RethinkSciLab 的双语研究刊物，追踪人工智能如何改变科学发现、材料研发和制造业。{% else %}A bilingual publication by RethinkSciLab on how AI is changing science, materials, manufacturing and traditional industries.{% endif %}</p>
    <a href="https://x.com/RethinkSciLab">@RethinkSciLab ↗</a>
  </section>
</div>
{% endfor %}
