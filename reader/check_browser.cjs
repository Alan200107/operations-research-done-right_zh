// 维护者测试。使用独立的 Playwright 环境，不连接个人浏览器配置。
const engine = process.env.BROWSER_ENGINE || "chromium";
if (!["chromium","firefox","webkit"].includes(engine)) throw Error("未知浏览器引擎 " + engine);
const browserType = require("playwright")[engine];
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {pathToFileURL} = require("node:url");
const {execFileSync} = require("node:child_process");
const root = path.resolve(__dirname, "..");
const index = path.join(root, "index.html");
const url = process.argv[2] || pathToFileURL(index).href;
const python = process.env.PYTHON || "python3";
const ids = Array.from({length:22}, (_,i) => "ch"+String(i+1).padStart(2,"0")).concat("cA","cB","cC");

async function navigationBatch(page,sections) {
  await page.addScriptTag({path:path.join(__dirname,"checks.js")});
  return page.evaluate(sections=>checkLinks(document,sections),sections);
}

async function navigation(page) {
  // 分组测试，避免在同一标签页内密集修改历史记录触发浏览器的导航限流。
  const batches=[["home","setup","resources","record"],["fast","challenge"]];
  for(let n=0;n<ids.length;n+=5) batches.push(ids.slice(n,n+5));
  const visited=new Set(), errors=[];
  let count=0;
  for(const batch of batches) {
    const tab=await page.context().newPage();
    try {
      await tab.goto(url);
      const report=await navigationBatch(tab,batch);
      count+=report.count;
      errors.push(...report.errors);
      report.targets.forEach(h=>visited.add(h));
    } finally {await tab.close();}
  }
  assert.deepEqual(errors,[]);
  console.log("站内链接",count,"个，目标",visited.size,"个");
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
    files = [*Path("examples").glob("*.py"), *Path("examples").glob("*.csv"), Path("requirements.txt")]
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
  assert.equal(report[0],132);
  console.log("判断选项、折叠区和公式",report);
  const scenarios = [["ch05",2.1,"[0.025, 1.000]"],["ch05",3.3,"B 权重 0.325"],
                     ["ch05",6,"载荷 (1, 1)　1.000"],["ch05",4,"载荷 (1, 2)　0.500"],
                     ["ch05",4,"收益乘子 0.3750"],["ch14",8,"下界 41.00"],["ch04",12,"成本 24 元"],["ch09",1,"整数成本 8"],["ch18",7,"平均损失 4"],
                     ["ch19",60,"无差异"],["ch20",8,"期望成本 18"]];
  for (const [id,k,result] of scenarios) {
    await page.goto(url+"#"+id);
    const range = page.locator("#"+id+"-range");
    await range.fill(await range.getAttribute("max")); await range.fill(String(k));
    assert.ok((await page.locator("#"+id+" .lab output").textContent()).includes(result),id);
  }
  await page.goto(url+"#cA");
  const timeline=page.locator("#cA details").filter({has:page.locator(".gantt")});
  if (!await timeline.evaluate(d=>d.open)) await timeline.locator("summary").click();
  const values=["3 → 2","6 → 6","11 → 3","19 → 19"];
  for (const [i,want] of values.entries()) {
    await page.locator(".gantt button").nth(i).click();
    assert.ok((await page.locator(".gantt p").textContent()).includes(want));
  }
}

async function records(page,context) {
  const other=await context.newPage();
  await page.goto(url+"#ch01");
  await other.goto(url+"#ch04");
  const note="临界点 <b>12</b>";
  await page.bringToFront();
  await page.click("#ch01 textarea");
  await page.fill("#ch01 textarea",note);
  await other.bringToFront();
  await other.click("#ch04 textarea");
  await other.fill("#ch04 textarea","第二个标签页");
  await page.bringToFront();
  await page.reload();
  assert.equal(await page.inputValue("#ch01 textarea"),note);
  assert.equal(await page.inputValue("#ch04 textarea"),"第二个标签页");
  await other.close();
  const mins=page.locator("#ch01 input[type=number]");
  await mins.fill("91"); await mins.fill("-2"); await mins.blur();
  assert.equal(await mins.inputValue(),"91");
  await mins.fill("1.00000001"); await mins.blur();
  assert.equal(await mins.inputValue(),"91");
  await page.reload();
  assert.equal(await page.inputValue("#ch01 textarea"),note);
  assert.equal(await mins.inputValue(),"91");
  await page.locator("#ch01 .picks button").nth(1).click();
  await page.check("#ch01 input[type=checkbox]");
  await page.click("#theme");
  await page.click("#status");
  assert.equal(await page.locator("#entries b").count(),0);
  assert.ok((await page.locator("#stats").textContent()).includes("1 / 25"));
  const event=page.waitForEvent("download");
  await page.click("#save");
  const backup=await (await event).path();
  const data=JSON.parse(fs.readFileSync(backup,"utf8"));
  assert.equal(data.units.ch01.note,note);
  assert.equal(data.units.ch01.answers[0],"错");
  await page.setInputFiles("#upload",{name:"bad.json",mimeType:"application/json",
    buffer:Buffer.from('{"version":1,"units":[]}')});
  await page.getByText("导入失败",{exact:false}).waitFor();
  await page.goto(url+"#ch01"); await page.fill("#ch01 textarea","另一条记录");
  await page.click("#status");
  page.once("dialog",d=>d.accept());
  await page.setInputFiles("#upload",backup);
  await page.getByText("已导入 25",{exact:false}).waitFor();
  await page.reload();
  assert.equal(await page.inputValue("#ch01 textarea"),note);
  assert.equal(await page.locator("#ch01 .pass").count(),1);
  assert.equal(await page.locator("html[data-night]").count(),1);
  await page.click("#theme");
  // 在旧版存档上同时写两章，刷新后再检查原始数据和新改动。
  const legacy=await context.browser().newContext();
  try {
    const a=await legacy.newPage(), b=await legacy.newPage();
    await a.goto(url);
    const old={version:1,last:"c13",night:true,units:{}};
    for(const id of Array.from({length:20},(_,i)=>"c"+String(i+1).padStart(2,"0")).concat("cA","cB","cC"))
      old.units[id]={note:"记录 "+id,minutes:42,done:false,answers:["错","",""]};
    old.units.c01=data.units.ch01;
    for(const id of ["c15","c19","c20"]) old.units[id].answers=["对","对","错"];
    const migratedAnswers=async()=>{
      const selected=await a.locator(".quiz [aria-pressed=true]").count();
      assert.equal(selected,25);
      assert.ok((await a.textContent("#stats")).includes(" / "+selected+" 道已答题"));
      for(const id of ["ch17","ch21","ch22"]){
        const feedback=await a.locator("#"+id+" .picks output").allTextContents();
        assert.deepEqual(feedback,["再想一想","正确",id==="ch21" ? "" : "正确"]);
      }
    };
    await a.evaluate(value=>{
      const key="operations-research-zh-v1";
      localStorage.setItem(key,JSON.stringify(value));
      localStorage.setItem(key+":c05",JSON.stringify({generation:"",value:{...value.units.c05,note:"匹配问题"}}));
      localStorage.setItem(key+":last",JSON.stringify({generation:"",value:"c17"}));
    },old);
    await a.reload();
    assert.equal(await a.inputValue("#ch01 textarea"),note);
    assert.equal(await a.getAttribute("#start","href"),"#ch19");
    assert.equal(await a.inputValue("#ch06 textarea"),"匹配问题");
    assert.equal(await a.inputValue("#ch05 textarea"),"");
    assert.equal(await a.inputValue("#ch14 textarea"),"");
    assert.equal(await a.inputValue("#ch15 textarea"),"记录 c13");
    assert.equal(await a.inputValue("#ch22 textarea"),"记录 c20");
    await migratedAnswers();
    assert.equal(await a.locator("#ch15 [aria-pressed=true]").count(),1);
    assert.equal(await a.inputValue("#cC textarea"),"记录 cC");
    await a.goto(url+"#c05-s3");
    await a.waitForSelector("#ch06-s3:visible");
    await a.goto(url+"#c14");
    await a.waitForSelector("#ch16:visible");
    await a.goto(url+"#memoc19");
    await a.waitForSelector("#memoch21:visible");
    assert.equal(await a.inputValue("#memoch21"),"记录 c19");
    await a.goto(url+"#record");
    a.once("dialog",d=>d.accept());
    await a.setInputFiles("#upload",{name:"old.json",mimeType:"application/json",
      buffer:Buffer.from(JSON.stringify(old))});
    await a.getByText("已迁移旧版 23",{exact:false}).waitFor();
    await a.reload();
    await migratedAnswers();
    assert.equal(await a.inputValue("#ch06 textarea"),"记录 c05");
    assert.equal(await a.getAttribute("#start","href"),"#ch15");
    // 同一页再次导入，取消后不能沿用上一次的成功提示。
    let prompt;
    a.once("dialog",d=>{prompt=d.message(); return d.dismiss();});
    await a.setInputFiles("#upload",backup);
    await a.getByText("已取消导入",{exact:false}).waitFor();
    assert.match(prompt,/替换.*全部.*导出/);
    await a.reload();
    assert.equal(await a.inputValue("#ch06 textarea"),"记录 c05");
    await Promise.all([a.goto(url+"#ch02"),b.goto(url+"#ch03")]);
    // 两页并发写入不同章节。后台页不能与前台页同时获得键盘焦点。
    const input=(tab,id,value)=>tab.locator(id+" textarea").evaluate((el,text)=>{
      el.value=text;
      el.dispatchEvent(new Event("input",{bubbles:true}));
    },value);
    await Promise.all([input(a,"#ch02","两台机器"),input(b,"#ch03","双重检查")]);
    await a.bringToFront();
    await a.reload();
    assert.equal(await a.inputValue("#ch02 textarea"),"两台机器");
    assert.equal(await a.inputValue("#ch03 textarea"),"双重检查");
    assert.equal(await a.inputValue("#ch01 textarea"),note);
    console.log("旧版章节及小节链接、分章记录与备份迁移通过");
  } finally {await legacy.close();}
  // 损坏的分章记录不能阻止确认后的整本恢复。确认前应原样保留。
  const damaged=await context.browser().newContext();
  try {
    const tab=await damaged.newPage(), badKey="operations-research-zh-v2:ch01";
    tab.setDefaultTimeout(6000);
    await tab.goto(url+"#record");
    await tab.evaluate(k=>localStorage.setItem(k,JSON.stringify({
      generation:"",value:{minutes:1.00000001,note:"原笔记",answers:["错","",""],done:true}
    })),badKey);
    await tab.reload();
    assert.equal(await tab.inputValue("#ch01 textarea"),"原笔记");
    assert.equal(await tab.inputValue("#ch01 input[type=number]"),"1");
    assert.ok(!await tab.isVisible("#warning"));
    await tab.evaluate(k=>localStorage.setItem(k,"{"),badKey);
    await tab.reload();
    assert.ok(await tab.isVisible("#warning"));
    tab.once("dialog",d=>d.dismiss());
    await tab.setInputFiles("#upload",backup);
    await tab.getByText("已取消导入",{exact:false}).waitFor();
    assert.equal(await tab.evaluate(k=>localStorage.getItem(k),badKey),"{");
    tab.once("dialog",d=>d.accept());
    await tab.setInputFiles("#upload",backup);
    await tab.getByText("已导入 25",{exact:false}).waitFor();
    await tab.reload();
    assert.ok(!await tab.isVisible("#warning"));
    assert.equal(await tab.inputValue("#ch01 textarea"),note);
  } finally {await damaged.close();}
  // 存储空间不足时也应能在当前标签页打开已有备份。
  const restricted=await context.browser().newContext();
  try {
    await restricted.addInitScript(()=>{
      Storage.prototype.setItem=()=>{throw new DOMException("Full","QuotaExceededError");};
    });
    const tab=await restricted.newPage();
    tab.setDefaultTimeout(6000);
    await tab.goto(url+"#record");
    tab.once("dialog",d=>d.accept());
    await tab.setInputFiles("#upload",backup);
    await tab.getByText("已临时恢复备份",{exact:false}).waitFor();
    assert.equal(await tab.inputValue("#ch01 textarea"),note);
    assert.ok(await tab.locator("#warning").isVisible());
  } finally {await restricted.close();}
  console.log("跨标签页笔记、用时、导入拒绝、备份恢复、配色与进度通过");
}

// 用同一份新建的临时配置启动两次 Chrome，避免把刷新视为跨会话保存。
async function restartChrome(options) {
  const profile=fs.mkdtempSync(path.join(require("node:os").tmpdir(),"or-reader-"));
  try {
    for (const first of [true,false]) {
      const ctx=await browserType.launchPersistentContext(profile,{
        ...options,viewport:{width:375,height:812},isMobile:true,hasTouch:true,deviceScaleFactor:2
      });
      try {
        const tab=ctx.pages()[0] || await ctx.newPage();
        tab.setDefaultTimeout(8000);
        await tab.goto(url);
        if (first) {
          await tab.tap("#menu");
          await tab.tap('aside a[href="#ch19"]');
          await tab.waitForSelector("#ch19:visible");
          await tab.tap("#ch19 .sub a");
          await tab.waitForURL(/#ch19-s\d+$/);
          await tab.fill("#ch19 textarea","动态规划\n核对边界条件");
          await tab.fill("#ch19 input[type=number]","72");
          await tab.tap("#ch19 input[type=checkbox]");
          await tab.tap("#ch19 .picks button");
          await tab.tap("#theme");
          await tab.goto(url+"#cC");
          await tab.fill("#cC textarea","比较两套方案");
          assert.equal(await tab.isVisible("#warning"),false);
        } else {
          assert.equal(await tab.getAttribute("#start","href"),"#cC");
          await tab.tap("#start");
          await tab.waitForSelector("#cC:visible");
          assert.equal(await tab.inputValue("#cC textarea"),"比较两套方案");
          assert.equal(await tab.inputValue("#ch19 textarea"),"动态规划\n核对边界条件");
          assert.equal(await tab.inputValue("#ch19 input[type=number]"),"72");
          assert.equal(await tab.isChecked("#ch19 input[type=checkbox]"),true);
          assert.equal(await tab.locator("#ch19 .picks [aria-pressed=true]").count(),1);
          assert.equal(await tab.locator("html[data-night]").count(),1);
          assert.equal(await tab.textContent("#status"),"1 / 25");
        }
      } finally {await ctx.close();}
    }
    console.log("触屏目录、章节深链与浏览器重启后继续阅读、笔记、计时、答题、进度和配色通过");
  } finally {fs.rmSync(profile,{recursive:true,force:true});}
}

async function quickRoute(page) {
  await page.setViewportSize({width:320,height:760});
  await page.goto(url+"#home");
  const before=await page.textContent("#status");
  const last=await page.getAttribute("#start","href");
  await page.click('.shortcuts a[href="#fast"]');
  for (const [gate,answer] of [["lp",32],["match",1]]) {
    const form=page.locator("#"+gate+"-gate");
    await form.locator("input").fill("0");
    await form.locator("button").click();
    assert.doesNotMatch(await form.locator("output").innerText(),/数值正确/);
    await form.locator("input").fill(String(answer));
    await form.locator("button").click();
    assert.match(await form.locator("output").innerText(),/数值正确/);
  }
  await page.click('#fast a[href="#focus"]');
  await page.waitForURL(/#focus$/);
  const references=await page.locator("#related a").evaluateAll(links=>links.map(a=>a.pathname+a.hash));
  assert.deepEqual(references,["/quantitative-finance-done-right_zh/#s7.3","/quantitative-finance-done-right_zh/#s4.4",
    "/LLM-done-right_zh/#unit-25-read-3","/LLM-done-right_zh/#unit-27-read-6",
    "/LLM-done-right_zh/projects/fast.html#gpt","/quantitative-finance-done-right_zh/#fast"]);
  await page.click('#fast .primary');
  await page.waitForSelector("#challenge:visible");
  assert.equal(await page.locator("#challenge tbody tr").count(),5);
  assert.ok(await page.locator("#challenge .tablewrap").evaluate(e=>e.scrollWidth===e.clientWidth));
  const download=page.waitForEvent("download");
  await page.click("#challenge [download]");
  const sample=await (await download).path();
  assert.ok(fs.readFileSync(sample).equals(fs.readFileSync(path.join(root,"examples","queue.csv"))));
  await page.click('#challenge a[href="#interview"]');
  await page.waitForSelector("#interview:visible");
  assert.ok(await page.locator("#shift").evaluate(e=>e.parentElement.scrollWidth===e.parentElement.clientWidth));
  await page.click("#interview-key summary");
  const score=page.locator("#rubric output");
  const items=page.locator("#rubric input");
  assert.equal(await items.count(),5);
  for(let k=0;k<5;k++) await items.nth(k).check();
  assert.match(await score.innerText(),/待补练/);
  const bounds=page.locator("#interview-bounds input");
  for (const values of [[1,1,3],[3,2,2],[2,1,2],[2,3,3]]) {
    for(let i=0;i<3;i++) await bounds.nth(i).fill(String(values[i]));
    assert.match(await score.innerText(),/待补练/);
  }
  await bounds.last().fill("2");
  assert.match(await score.innerText(),/5 \/ 5.*通过/);
  await bounds.last().fill("");
  assert.match(await score.innerText(),/待补练/);
  await bounds.last().fill("2");
  for(let k=0;k<5;k++) {
    await items.nth(k).uncheck();
    assert.match(await score.innerText(),k===0 || k===4 ? /4 \/ 5.*通过/ : /4 \/ 5.*待补练/);
    await items.nth(k).check();
  }
  await items.nth(0).uncheck();
  await items.nth(4).uncheck();
  assert.match(await score.innerText(),/3 \/ 5.*待补练/);
  await page.click('#menu');
  await page.click('aside a[href="#fast"]');
  await page.waitForSelector("#fast:visible");
  assert.equal(await page.textContent("#status"),before);
  assert.equal(await page.getAttribute("#start","href"),last);
  await page.click('.focus-list a[href="#cC-s7"]');
  await page.waitForSelector("#cC-s7:visible");
  assert.match(await page.innerText("#cC-s7"),/相同日志/);
  await page.goBack();
  await page.waitForSelector("#fast:visible");
  assert.equal(await page.inputValue("#lp-gate input"),"32");
  console.log("8 小时路线、诊断、实作下载、模拟面试评分、完成状态与项目 C 跳转通过");
}

async function responsive(page) {
  await page.setViewportSize({width:390,height:844});
  await page.click("#menu");
  await page.fill("#search","全幺模性与整数间隙");
  assert.equal(await page.locator("#side section a:visible").count(),1);
  await page.click('aside a[href="#ch09"]');
  await page.waitForSelector("#ch09:visible");
  assert.equal(await page.inputValue("#search"),"");
  await page.locator("#ch09 .sub a").last().click();
  await page.click("#menu");
  await page.goBack();
  await page.waitForSelector("#side",{state:"hidden"});
  assert.equal(await page.getAttribute("#menu","aria-expanded"),"false");
  await page.goForward();
  await page.reload();
  assert.ok(await page.locator("#ch09").isVisible());
  await page.goto(url+"#c%30%31");
  await page.waitForSelector("#ch01:visible");
  await page.evaluate(()=>{
    document.querySelectorAll("details").forEach(d=>d.open=true);
    document.querySelectorAll(".page").forEach(p=>p.hidden=false);
  });
  await page.addScriptTag({path:path.join(__dirname,"checks.js")});
  let formulas=0;
  for (const width of [320,375,390,620,768,840,841,1024,1280,1600]) {
    await page.setViewportSize({width,height:844});
    const result=await page.evaluate(()=>checkMath(document));
    assert.deepEqual(result.errors,[],"数学公式宽度 "+width+" "+result.errors.slice(0,4).join(", "));
    assert.equal(result.count,fs.readFileSync(index,"utf8").match(/<math /g).length);
    formulas=result.count;
    const bad=await page.evaluate(()=>{
      const overflow=[...document.querySelectorAll(".page")].filter(p=>p.scrollWidth>p.clientWidth+2);
      const math=[...document.querySelectorAll("math")].filter(m=>!m.getBoundingClientRect().height);
      return [document.documentElement.scrollWidth-innerWidth,overflow.map(p=>p.id),math.length];
    });
    assert.deepEqual(bad,[0,[],0],"页面宽度 "+width+" "+JSON.stringify(bad));
  }
  console.log("移动端搜索、历史、10 个视口宽度通过，每个宽度核对公式",formulas,"条");
}

(async()=>{
  const options={
    executablePath:process.env.BROWSER_EXECUTABLE || undefined,
    channel:engine === "chromium" ? process.env.BROWSER_CHANNEL : undefined,
    headless:true
  };
  const browser=await browserType.launch(options);
  console.log(engine, browser.version(), url.startsWith("file:") ? "离线版" : url);
  try {
    const ctx=await browser.newContext({viewport:{width:1360,height:850}});
    const errors=[];
    ctx.on("page",p=>p.on("pageerror",e=>errors.push(e.message)));
    const page=await ctx.newPage();
    page.setDefaultTimeout(6000);
    await page.goto(url);
    await page.waitForSelector(".ready #home:visible");
    assert.equal(await page.locator(".lesson").count(),25);
    assert.equal(await page.locator(".lesson h3").count()>=132,true);
    assert.equal(await page.locator(".lesson[id^=ch] h3").count(),132);
    assert.equal(await page.locator(".lesson").evaluateAll(nodes=>nodes.reduce((a,e)=>a+Number(e.dataset.hours),0)),68);
    assert.ok((await page.textContent("#stats")).includes("78.0 小时"));
    await navigation(page);
    await downloads(page);
    await exercises(page);
    await records(page,ctx);
    await quickRoute(page);
    await responsive(page);
    assert.deepEqual(errors,[]);
  } finally {
    await browser.close();
  }
  if(engine==="chromium" && !url.startsWith("file:")) await restartChrome(options);
})().catch(e=>{console.error(e);process.exitCode=1;});
