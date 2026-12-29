// 维护者测试。使用独立的 Playwright Chromium 环境，不连接个人浏览器配置。
const {chromium} = require("playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {pathToFileURL} = require("node:url");
const {execFileSync} = require("node:child_process");
const root = path.resolve(__dirname, "..");
const index = path.join(root, "index.html");
const url = process.argv[2] || pathToFileURL(index).href;
const python = process.env.PYTHON || "python3";
const ids = Array.from({length:20}, (_,i) => "c"+String(i+1).padStart(2,"0")).concat("cA","cB","cC");

async function navigation(page) {
  const report = await page.evaluate(async ids => {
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
      await new Promise(resolve => {
        window.addEventListener("hashchange", resolve, {once:true});
        action();
      });
    }
    const pages = ["home","setup","resources","record",...ids];
    for (const id of pages) {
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
            box.top < innerHeight, "落点 "+hash+" 在 "+box.top);
        count++; targets.add(hash);
      }
    }
    return {errors,count,unique:targets.size};
  },ids);
  assert.deepEqual(report.errors,[]);
  console.log("站内链接",report.count,"个，目标",report.unique,"个");
}

async function downloads(page) {
  const files = await page.locator("a[download]").evaluateAll(links =>
    links.filter(a=>a.href.startsWith("data:")).map(a=>[a.download,a.href.split(",")[1]]));
  for (const [name, data] of files) {
    if (name.endsWith(".zip")) continue;
    assert.match(name,/^[\w.-]+$/);
    assert.ok(fs.readFileSync(path.join(root,"examples",name)).equals(Buffer.from(data,"base64")), name);
  }
  await page.goto(url+"#download");
  const download = async selector => {
    const event = page.waitForEvent("download");
    await page.click(selector);
    return (await event).path();
  };
  const archive = await download("a[download$='.zip']");
  execFileSync(python, ["-c",`
from pathlib import Path
from zipfile import ZipFile
import sys
with ZipFile(sys.argv[1]) as z:
    files = [*Path("examples").glob("*.py"), Path("examples/workshop.csv"), Path("requirements.txt")]
    assert sorted(z.namelist()) == sorted(p.as_posix() for p in files)
    assert all(p.read_bytes() == z.read(p.as_posix()) for p in files)
`,archive], {cwd:root});
  if (!url.startsWith("file:")) {
    const single = await download("#single");
    assert.ok(fs.readFileSync(index).equals(fs.readFileSync(single)),"下载的阅读版与本地不同");
  }
  console.log("内嵌下载",files.length,"个，逐字节核对通过");
}

async function exercises(page) {
  const report = await page.evaluate(() => {
    const quizzes = [...document.querySelectorAll(".quiz")];
    let checked=0;
    for (const ol of quizzes) {
      const answers = Array.from(ol.nextElementSibling.querySelectorAll("li"),i=>i.textContent.trim()[0]);
      [...ol.children].forEach((li,i) => {
        for (const b of li.querySelectorAll("button")) {
          b.click();
          if(li.querySelector("output").textContent !== (b.textContent===answers[i] ? "正确":"再想一想")) {
            throw Error(ol.closest("article").id);
          }
          b.click();
          if(li.querySelector("output").textContent) throw Error("未取消");
          checked++;
        }
      });
    }
    const answers = [...document.querySelectorAll("details")];
    for (const d of answers) {
      d.open=false;
      d.querySelector("summary").click();
      if(!d.open || d.children.length<2) throw Error("展开答案失败");
    }
    return [checked,answers.length,document.querySelectorAll("math").length];
  });
  assert.equal(report[0],120);
  console.log("判断选项、折叠区和公式",report);
  const scenarios = [["c04",12,"成本 24 元"],["c08",1,"整数成本 8"],["c16",7,"平均损失 4"],
                     ["c17",60,"无差异"],["c18",8,"期望成本 18"]];
  for (const [id,k,result] of scenarios) {
    await page.goto(url+"#"+id);
    const range = page.locator("#"+id+"-range");
    await range.fill("0"); await range.fill(String(k));
    assert.ok((await page.locator("#"+id+" .lab output").textContent()).includes(result),id);
  }
  await page.goto(url+"#cA");
  const values=["3 → 2","6 → 6","11 → 3","19 → 19"];
  for (const [i,want] of values.entries()) {
    await page.locator(".gantt button").nth(i).click();
    assert.ok((await page.locator(".gantt p").textContent()).includes(want));
  }
}

async function records(page,context) {
  const other=await context.newPage();
  await page.goto(url+"#c01");
  await other.goto(url+"#c04");
  const note="临界点 <b>12</b>";
  await page.fill("#c01 textarea",note);
  await other.fill("#c04 textarea","第二个标签页");
  await page.reload();
  assert.equal(await page.inputValue("#c01 textarea"),note);
  assert.equal(await page.inputValue("#c04 textarea"),"第二个标签页");
  await other.close();
  const mins=page.locator("#c01 input[type=number]");
  await mins.fill("91"); await mins.fill("-2"); await mins.blur();
  assert.equal(await mins.inputValue(),"91");
  await page.locator("#c01 .picks button").nth(1).click();
  await page.check("#c01 input[type=checkbox]");
  await page.click("#theme");
  await page.click("#status");
  assert.equal(await page.locator("#entries b").count(),0);
  assert.ok((await page.locator("#stats").textContent()).includes("1 / 23"));
  const event=page.waitForEvent("download");
  await page.click("#save");
  const backup=await (await event).path();
  const data=JSON.parse(fs.readFileSync(backup,"utf8"));
  assert.equal(data.units.c01.note,note);
  assert.equal(data.units.c01.answers[0],"错");
  await page.setInputFiles("#upload",{name:"bad.json",mimeType:"application/json",
    buffer:Buffer.from('{"version":1,"units":[]}')});
  await page.getByText("导入失败",{exact:false}).waitFor();
  await page.goto(url+"#c01"); await page.fill("#c01 textarea","另一条记录");
  await page.click("#status");
  page.once("dialog",d=>d.accept());
  await page.setInputFiles("#upload",backup);
  await page.getByText("已导入 23",{exact:false}).waitFor();
  await page.reload();
  assert.equal(await page.inputValue("#c01 textarea"),note);
  assert.equal(await page.locator("#c01 .pass").count(),1);
  assert.equal(await page.locator("html[data-night]").count(),1);
  await page.click("#theme");
  console.log("跨标签页笔记、用时、导入拒绝、备份恢复、配色与进度通过");
}

async function responsive(page) {
  await page.setViewportSize({width:390,height:844});
  await page.click("#menu");
  await page.fill("#search","全幺模性与整数间隙");
  assert.equal(await page.locator("#side section a:visible").count(),1);
  await page.click('aside a[href="#c08"]');
  await page.waitForSelector("#c08:visible");
  assert.equal(await page.inputValue("#search"),"");
  await page.locator("#c08 .sub a").last().click();
  await page.goBack();
  await page.goForward();
  await page.reload();
  assert.ok(await page.locator("#c08").isVisible());
  await page.evaluate(()=>{
    document.querySelectorAll("details").forEach(d=>d.open=true);
    document.querySelectorAll(".page").forEach(p=>p.hidden=false);
  });
  for (const width of [320,375,390,620,768,840,841,1024,1280,1600]) {
    await page.setViewportSize({width,height:844});
    const bad=await page.evaluate(()=>{
      const overflow=[...document.querySelectorAll(".page")].filter(p=>p.scrollWidth>p.clientWidth+2);
      const math=[...document.querySelectorAll("math")].filter(m=>!m.getBoundingClientRect().height);
      return [document.documentElement.scrollWidth-innerWidth,overflow.map(p=>p.id),math.length];
    });
    assert.deepEqual(bad,[0,[],0],"页面宽度 "+width+" "+JSON.stringify(bad));
  }
  console.log("移动端搜索、历史、10 个视口宽度通过");
}

(async()=>{
  const browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL || undefined,headless:true});
  try {
    const ctx=await browser.newContext({viewport:{width:1360,height:850}});
    const errors=[];
    ctx.on("page",p=>p.on("pageerror",e=>errors.push(e.message)));
    const page=await ctx.newPage();
    page.setDefaultTimeout(6000);
    await page.goto(url);
    await page.waitForSelector(".ready #home:visible");
    await navigation(page);
    await downloads(page);
    await exercises(page);
    await records(page,ctx);
    await responsive(page);
    assert.deepEqual(errors,[]);
  } finally {
    await browser.close();
  }
})().catch(e=>{console.error(e);process.exitCode=1;});
