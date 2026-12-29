(() => {
  "use strict";
  const $ = (selector, root = document) => root.querySelector(selector);
  const all = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const el = (tag, text, cls) => {
    const item = document.createElement(tag);
    if (text !== undefined) item.textContent = text;
    if (cls) item.className = cls;
    return item;
  };
  const lessons = all(".lesson");
  const pages = all("main > .page");
  if (location.protocol === "file:") $("#single").hidden = true;
  // 浏览器自测只在专用 iframe 中创建记录，不读写读者的学习进度。
  const checking = window !== window.top && location.search === "?reader-check";
  document.documentElement.toggleAttribute("data-reader-check",checking);
  const key = checking ? "operations-research-zh-check-v1" : "operations-research-zh-v1";
  const fields = ["last","night",...lessons.map(p=>p.id)];
  const storageKey = id => key+":"+id;
  const fresh = () => ({
    version:1, night:false, last:"",
    units: Object.fromEntries(lessons.map(p => [p.id, {
      note:"", minutes:null, done:false, answers:["","",""]
    }]))
  });

  function validate(data) {
    const ids = lessons.map(p => p.id);
    if (data?.version !== 1 || typeof data.night !== "boolean" ||
        !(data.last === "" || ids.includes(data.last)) ||
        !data.units || Array.isArray(data.units) || Object.keys(data.units).length !== ids.length) {
      throw Error("未知的备份格式");
    }
    for (const id of ids) {
      const r = data.units[id];
      if (typeof r?.note !== "string" || typeof r.done !== "boolean" ||
          !(r.minutes === null || (Number.isInteger(r.minutes) && r.minutes >= 0 && r.minutes <= 99999)) ||
          !Array.isArray(r.answers) || r.answers.length !== 3 ||
          !r.answers.every(v => ["", "对", "错"].includes(v))) throw Error("单元数据不完整");
    }
    return data;
  }

  let state = fresh(), snapshot = [], memoryOnly = false, generation = "";
  const redraw = [];
  function temporary() {
    memoryOnly = true;
    $("#warning").hidden = false;
  }
  function sync() {
    if (memoryOnly) return false;
    try {
      // 原有整本存档保留为基线。导入新备份后只接受同一批次的修改。
      const current = [localStorage.getItem(key), ...fields.map(id=>localStorage.getItem(storageKey(id)))];
      if (current.every((value,i)=>value===snapshot[i])) return false;
      const base = current[0] === null ? fresh() : JSON.parse(current[0]);
      const revision = base.generation || "";
      delete base.generation;
      fields.forEach((id,i) => {
        const part = JSON.parse(current[i+1]);
        if (part?.generation !== revision) return;
        if (id==="last" || id==="night") base[id] = part.value;
        else base.units[id] = part.value;
      });
      state = validate(base);
      generation = revision;
      snapshot = current;
      return true;
    } catch {
      // 保留原记录，避免以空白数据覆盖损坏或暂时不可读的存档。
      temporary();
      return false;
    }
  }
  function updateView() {
    redraw.forEach(fn => fn());
    theme(); refresh();
    if (!$("#record").hidden) notebook();
  }
  function change(id, edit, quiet = false) {
    // 各单元独立保存，两个标签页同时编辑不同章节不会覆盖彼此。
    const changed = sync();
    edit(state);
    if (!memoryOnly) {
      try {
        const value = id==="last" || id==="night" ? state[id] : state.units[id];
        const raw = JSON.stringify({generation,value});
        const pos = fields.indexOf(id)+1;
        if (raw !== snapshot[pos]) localStorage.setItem(storageKey(id),raw);
        snapshot[pos] = raw;
      } catch {
        temporary();
      }
    }
    if (!quiet || changed) updateView();
  }
  sync();
  window.addEventListener("storage", e => {
    if ((e.key === key || e.key === null || e.key.startsWith(key+":")) && sync()) updateView();
  });
  window.addEventListener("pageshow", () => {if (sync()) updateView();});
  function theme() {
    document.documentElement.toggleAttribute("data-night", state.night);
    $("#theme").textContent = state.night ? "日间" : "夜间";
  }
  $("#theme").onclick = () => change("night",s => {s.night = !s.night;});
  theme();
  function refresh() {
    let count=0, total=0, estimated=0, attempted=0, correct=0;
    for (const p of lessons) {
      const r = state.units[p.id];
      const a = $('#side a[href="#' + p.id + '"]');
      a.classList.toggle("done", r.done);
      if (r.done) count++;
      total += r.minutes || 0;
      estimated += r.done ? (r.minutes ?? Number(p.dataset.hours)*60)
        : Math.max(Number(p.dataset.hours)*60,r.minutes || 0);
      attempted += r.answers.filter(Boolean).length;
      correct += all(".pass",p).length;
    }
    $("progress").value = count;
    $("#status").textContent = count + " / 23";
    $("#stats").textContent = "已完成 " + count + " / 23 个单元，判断题答对 " + correct + " / " +
      attempted + " 道已答题。已填用时共 " + total + " 分钟。按已完成单元的记录和其他单元的预算估算，全书约需 " +
      (10 + estimated/60).toFixed(1) + " 小时。";
    $("#start").href = "#" + (state.last || "c01");
    $("#start").textContent = state.last ? "继续阅读 " + state.last.slice(1) + " →" : "开始阅读 →";
  }
  function notebook() {
    const entries = $("#entries");
    entries.replaceChildren();
    for (const p of lessons) {
      const r = state.units[p.id];
      const row = el("div");
      const link = el("a", (r.done ? "✓　" : "") + p.id.slice(1) + "　" + p.dataset.name);
      link.href = "#" + p.id;
      row.append(link, el("small",r.minutes == null ? "　未计时" : "　"+r.minutes+" 分钟"));
      if (r.note) row.append(el("p",r.note));
      entries.append(row);
    }
  }
  for (const p of lessons) {
    const note = $("textarea",p), done = $('input[type="checkbox"]',p), mins = $('input[type="number"]',p);
    const readUnit = () => state.units[p.id];
    const editUnit = (fn, quiet) => change(p.id,s => fn(s.units[p.id]), quiet);
    const error = el("small","用时需为 0 至 99999 的整数分钟，未保存这次输入。","invalid");
    error.id = p.id + "-invalid";
    error.hidden = true;
    error.setAttribute("role","alert");
    mins.setAttribute("aria-describedby",error.id);
    $(".journal",p).append(error);
    redraw.push(() => {
      const r = readUnit();
      if (note.value !== r.note) note.value = r.note;
      if (document.activeElement !== mins) mins.value = r.minutes ?? "";
      done.checked = r.done;
    });
    note.oninput = () => {
      const value = note.value;
      editUnit(r => {r.note = value;}, true);
    };
    mins.oninput = () => {
      error.hidden = mins.validity.valid;
      mins.setAttribute("aria-invalid",String(!mins.validity.valid));
      if (!mins.validity.valid) return;
      const value = mins.value === "" ? null : Number(mins.value);
      editUnit(r => {r.minutes = value;});
    };
    mins.onblur = () => {
      mins.value = readUnit().minutes ?? "";
      mins.removeAttribute("aria-invalid");
    };
    mins.onfocus = () => {error.hidden = true;};
    done.onchange = () => {
      const value = done.checked;
      editUnit(r => {r.done = value;});
    };
    const list = $(".quiz",p);
    if (!list) continue;
    const keys = all("ol > li",list.nextElementSibling).map(li => li.textContent.trim()[0]);
    all(":scope > li",list).forEach((li,i) => {
      const wrap = el("div",undefined,"picks");
      const out = el("output");
      out.setAttribute("aria-live","polite");
      const choices = ["对","错"].map(value => {
        const button = el("button",value);
        button.onclick = () => editUnit(r => {r.answers[i] = r.answers[i] === value ? "" : value;});
        return button;
      });
      function mark() {
        const selected = readUnit().answers[i];
        choices.forEach(b => b.setAttribute("aria-pressed", String(b.textContent === selected)));
        out.textContent = !selected ? "" : selected === keys[i] ? "正确" : "再想一想";
        out.classList.toggle("pass",selected === keys[i]);
      }
      wrap.append(...choices, out); li.append(wrap); redraw.push(mark);
    });
  }
  $("#save").onclick = () => {
    if (sync()) updateView();
    const file = new Blob([JSON.stringify(state,null,2)], {type:"application/json"});
    const a = el("a"); a.href = URL.createObjectURL(file); a.download = "or-notebook.json";
    a.click(); setTimeout(() => URL.revokeObjectURL(a.href),2000);
  };
  $("#load").onclick = () => $("#upload").click();
  $("#upload").onchange = async e => {
    const file = e.target.files[0];
    if (!file) return;
    e.target.value = "";
    try {
      const next = validate(JSON.parse(await file.text()));
      if (!confirm("用这份备份替换浏览器里的学习记录？")) return;
      delete next.generation;
      const revision = Date.now().toString(36)+"-"+Math.random().toString(36).slice(2);
      try {
        localStorage.setItem(key, JSON.stringify({...next,generation:revision}));
        generation = revision;
        snapshot = [];
        memoryOnly = false;
        $("#warning").hidden = true;
      } catch {
        temporary();
      }
      state = next;
      all(".invalid").forEach(box => {box.hidden=true;});
      updateView();
      $("#notice").textContent = memoryOnly ?
        "已临时恢复备份。浏览器未能保存，刷新或关闭前请导出记录。" : "已导入 23 个单元的记录。";
    } catch { $("#notice").textContent = "导入失败，已有记录未替换。请检查备份格式和浏览器的本地存储权限。"; }
  };
  for (const pre of all("pre.python,pre.sh")) {
    const copy = el("button","复制代码","copy");
    copy.onclick = async () => {
      try { await navigator.clipboard.writeText(pre.textContent); copy.textContent = "已复制"; }
      catch {
        const range = document.createRange(); range.selectNodeContents(pre);
        const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
        copy.textContent = "已选中，请手动复制";
      }
      setTimeout(() => copy.textContent="复制代码",2200);
    };
    pre.before(copy);
  }
  $("#swap").onclick = () => {
    const switched = $(".diagram").classList.toggle("swapped");
    $("#swap").textContent = switched ? "交叉指派 · 4 元　交换 ↻" : "顺序指派 · 101 元　交换 ↻";
  };
  const sliders = {
    c04: ["自有工时上限",0,16,10,k => "成本 " + (60-3*Math.min(12,k)) + " 元　·　再增一小时可节省 " + (k<12?3:0) + " 元"],
    c08: ["治具套数",0,2,1,k => "松弛成本 " + (8-3*k) + "　·　整数成本 " + (k<2?8:2) + "　·　差 " + (k===1?3:0)],
    c16: ["每天备货量",0,9,2,k => {
      const positive = x => Math.max(0,x);
      const loss = d => positive(k-d)+9*positive(d-k);
      return "平均绝对误差 " + (4*Math.abs(2-k)+Math.abs(7-k))/5 + "　·　平均损失 " + (4*loss(2)+loss(7))/5;
    }],
    c17: ["明天到达概率（%）",0,100,60,k => "只剩一张，接单收入 60，等待的期望收入 " + k + "。"+(k<60?"今天接单。":k>60?"留到明天。":"两者无差异。")],
    c18: ["预订量",0,12,4,k => "期望成本 " + (2*k + 4*Math.max(4-k,0) + Math.max(10-k,0)) + "　·　最坏成本 " + (2*k + 5*Math.max(10-k,0))]
  };
  for (const box of all(".lab")) {
    const [title,min,max,value,formula] = sliders[box.closest("article").id];
    const label = el("label"), range = el("input"), result = el("output");
    range.type="range"; range.min=min; range.max=max; range.value=value;
    range.id=box.closest("article").id+"-range"; label.htmlFor=range.id;
    range.oninput = () => {label.textContent=title+"　"+range.value; result.textContent=formula(+range.value);};
    box.append(label,range,result); box.hidden=false; range.oninput();
  }
  const diagram=$(".gantt");
  if (diagram) {
    const options=[
      ["正常","BBBAA··","AABBB··",3,2],["仅停机","BBB·AA·","BBB·AA·",6,6],
      ["仅插单","BBBDAA·","AADBBB·",11,3],["停机并插单","BBB·DAA","BBB·DAA",19,19]
    ];
    const buttons=el("div",undefined,"actions"), graph=el("div");
    diagram.append(buttons,graph); diagram.hidden=false;
    function draw([title,left,right,a,b]) {
      graph.replaceChildren(el("p",title + "　·　加权拖期 " + a + " → " + b));
      for (const [name,seq] of [["时刻","2345678"],["EDD",left],["CP-SAT",right]]) {
        const row=el("div",undefined,"strip"); row.append(el("b",name));
        for (const c of seq) row.append(el("span",/[ABD]/.test(c)?c+"2":c,"s"+c));
        graph.append(row);
      }
      graph.append(el("small","每格为半小时的治具占用，· 表示空闲。"));
    }
    options.forEach(opt => {const b=el("button",opt[0]); b.onclick=()=>draw(opt); buttons.append(b);});
    draw(options[2]);
  }
  const side=$("#side");
  const index=lessons.map(p => {
    const source = p.cloneNode(true);
    all("footer,.journal,.sub,.picks,.copy,annotation",source).forEach(n => n.remove());
    return [$('#side a[href="#'+p.id+'"]'), source.textContent.toLowerCase()];
  });
  $("#search").oninput = e => {
    const q=e.target.value.trim().toLowerCase();
    let n=0;
    index.forEach(([a,txt]) => {a.hidden=!txt.includes(q); if (!a.hidden) n++;});
    all("nav section",side).forEach(s => s.hidden=!$("a:not([hidden])",s));
    $("#hits").hidden=!q; $("#hits").textContent="找到 "+n+" 个单元";
  };
  function menu(open) {
    side.classList.toggle("show",open);
    $("#menu").setAttribute("aria-expanded",String(open));
  }
  $("#menu").onclick=()=>menu(!side.classList.contains("show"));
  document.addEventListener("keydown",e=>{if(e.key==="Escape")menu(false);});
  document.addEventListener("click",e=>{
    if (e.target.closest("#side a") && $("#search").value) {
      $("#search").value="";
      $("#search").dispatchEvent(new Event("input"));
    }
    if (!e.target.closest("#menu") && (!e.target.closest("#side") || e.target.closest("a"))) menu(false);
  });
  function go() {
    menu(false);
    let id=location.hash.slice(1);
    try { id=decodeURIComponent(id); } catch { id=""; }
    const target=id ? document.getElementById(id) : null;
    const page=target?.closest(".page") || $("#home");
    pages.forEach(p=>p.hidden=p!==page);
    all("aside a").forEach(a=>{
      if(a.hash==="#"+page.id) a.setAttribute("aria-current","page");
      else a.removeAttribute("aria-current");
    });
    if (page.classList.contains("lesson")) {
      change("last",s => {s.last=page.id;});
    }
    if (page.id==="record") notebook();
    document.title=(page.dataset.name ? page.dataset.name+" · " : "")+"运筹优化的数学原理与求职实战";
    const current=$("aside [aria-current]");
    if(current && current.getClientRects().length && !current.hidden) {
      const pos=current.getBoundingClientRect(), zone=side.getBoundingClientRect();
      if(pos.top<zone.top || pos.bottom>zone.bottom) side.scrollTop+=pos.top-zone.top-zone.height/3;
    }
    if (target && target!==page && page.contains(target)) target.scrollIntoView();
    else window.scrollTo(0,0);
  }
  document.documentElement.classList.add("ready");
  window.addEventListener("hashchange",go);
  updateView(); go();
})();
