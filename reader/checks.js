// 在独立的测试文档内执行。兼容浏览器自测页和 Playwright 的页面上下文。
"use strict";

async function checkLinks(document, sections) {
  const window = document.defaultView;
  const location = window.location;
  const ids = Array.from({length:22}, (_,i) => "ch"+String(i+1).padStart(2,"0")).concat("cA","cB","cC");
  const errors = [], targets = new Set();
  let count = 0;
  const check = (ok, msg) => { if (!ok) errors.push(msg); };
  const list = sel => Array.from(document.querySelectorAll(sel));
  const visible = elem => elem && elem.getClientRects().length > 0;
  const unique = list("[id]").map(e=>e.id);
  check(unique.length === new Set(unique).size, "重复 ID");
  for (const selector of ["#side section a", ".part a"]) {
    const set = list(selector);
    check(set.length === ids.length, selector);
    set.forEach((a,i) => {
      const p = document.getElementById(ids[i]);
      check(a.hash === "#"+p.id && a.textContent.includes(p.dataset.name), "目录 " + a.hash);
    });
  }
  for (const [i,id] of ids.entries()) {
    const p = document.getElementById(id);
    const links = p.querySelectorAll("footer a");
    const expected = [ids[i-1] || "setup", "home", ids[i+1] || "record"];
    check(links.length === 3 && expected.every((n,j)=>links[j].hash==="#"+n), "页脚 " + id);
    const heads = Array.from(p.querySelectorAll("h2"));
    const sections = Array.from(p.querySelectorAll(".sub a"));
    check(heads.length === sections.length && heads.every((h,j) =>
      sections[j].hash === "#"+h.id && h.textContent.startsWith(sections[j].textContent)), "章内目录 " + id);
  }
  // 触发真实的链接默认动作，等待路由和布局更新。每次从该链接所属页出发。
  async function navigate(hash, action) {
    if (location.hash === hash) { action(); return; }
    await new Promise((resolve,reject) => {
      const timer=setTimeout(()=>reject(Error(location.hash+" 未能跳转到 "+hash)),3000);
      window.addEventListener("hashchange", () => {clearTimeout(timer); resolve();}, {once:true});
      action();
    });
  }
  for (const id of sections) {
    const page = document.getElementById(id);
    const start = () => navigate("#"+id, () => location.hash=id);
    await start();
    const links = list("#"+id+' a[href^="#"]');
    if (id==="home") links.push(...list('header a[href^="#"], #side a[href^="#"]'));
    for(const [n,original] of links.entries()) {
      await start();
      // 学习记录每次进入都按最新存档重建，不能复用上次的节点。
      const a = id === "record" ? page.querySelectorAll('a[href^="#"]')[n] : original;
      const details = a.closest("details");
      if(details) details.open = true;
      const hash = a.hash;
      const target = document.getElementById(hash.slice(1));
      if(!target || !visible(a)) {errors.push(id+" → "+hash+" 不可达"); continue;}
      const container = target.closest(".page");
      await navigate(hash, () => a.click());
      check(location.hash === hash && visible(target) && visible(container),id+" → "+hash);
      check(list("main>.page:not([hidden])").length === 1, "多页同时显示 "+hash);
      check(document.querySelector("aside [aria-current]")?.hash==="#"+container.id,"目录定位 "+hash);
      const box = target.getBoundingClientRect();
      if (target !== container) check(box.top >= document.querySelector("header").offsetHeight-1 &&
          box.top < window.innerHeight, "落点 "+hash+" 在 "+box.top);
      count++; targets.add(hash);
    }
  }
  return {errors,count,targets:[...targets]};
}

function checkMath(document) {
  // 在测试页一次展开所有折叠区，检查每条公式的实际排版和可滚动范围。
  const errors = [];
  const formulas = document.querySelectorAll("math");
  const pages = Array.from(document.querySelectorAll(".page"));
  const hidden = pages.filter(p=>p.hidden);
  const closed = Array.from(document.querySelectorAll("details:not([open])"));
  hidden.forEach(p=>p.hidden=false);
  closed.forEach(d=>d.open=true);
  let scrollable=0;
  try {
    if (document.documentElement.scrollWidth > document.defaultView.innerWidth+2) errors.push("整页横向溢出");
    for (const p of pages) {
      if (p.scrollWidth > p.clientWidth+2) errors.push(p.id+" 内容超宽");
    }
    if (!formulas.length || document.querySelectorAll(".eq").length !== formulas.length)
      errors.push("公式容器数量不匹配");
    for (const m of formulas) {
      const box = m.closest(".eq");
      const body = m.querySelector("semantics > :first-child");
      const tex = m.querySelector("annotation")?.textContent.trim();
      const label = m.closest(".page").id+" "+tex?.slice(0,45);
      if (!box || !body || !tex || m.querySelector("merror")) {
        errors.push("公式结构异常 "+label);
        continue;
      }
      const bounds=box.getBoundingClientRect();
      const initial=box.scrollLeft;
      if (initial) box.scrollLeft=0;
      const first=body.getBoundingClientRect();
      if (!first.width || !first.height || first.left < bounds.left-2 ||
          first.top < bounds.top-3 || first.bottom > bounds.bottom+3)
        errors.push("空白或裁切 "+label);
      if (box.scrollWidth > box.clientWidth + 1) {
        scrollable++;
        box.scrollLeft=box.scrollWidth;
        if (box.scrollLeft === 0) errors.push("无法滚动 "+label);
      }
      if (body.getBoundingClientRect().right > bounds.right+2) errors.push("末尾不可见 "+label);
      if (box.scrollLeft!==initial) box.scrollLeft=initial;
    }
  } finally {
    hidden.forEach(p=>p.hidden=true);
    closed.forEach(d=>d.open=false);
  }
  return {count:formulas.length,errors,scrollable};
}
