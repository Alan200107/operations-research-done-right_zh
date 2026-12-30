// 与 check_browser.cjs 使用相同的 Playwright 环境，默认直接打开单文件版。
const assert = require("node:assert/strict");
const path = require("node:path");
const {pathToFileURL} = require("node:url");
const engine = process.env.BROWSER_ENGINE || "chromium";
if (!["chromium","firefox","webkit"].includes(engine)) throw Error("未知浏览器引擎 "+engine);
const url = (process.argv[2] || pathToFileURL(path.resolve(__dirname,"../index.html")).href).split("#")[0];
const node = key => '.map-node[data-key="'+key+'"]';
const toggle = key => node(key)+" button.map-toggle";
const count = page => page.locator(".map-node:visible").count();

async function settle(page) {
  await page.evaluate(async()=>{
    await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
    const animations=document.querySelector("#map").getAnimations({subtree:true});
    await Promise.allSettled(animations.filter(a=>a.effect?.getTiming().iterations===1).map(a=>a.finished));
  });
}

// 从正文独立还原章节归属，检查每个小节都挂在正确的上级，没有漏链或重链。
async function inventory(page) {
  return page.evaluate(()=>{
    const data=JSON.parse(document.getElementById("map-data").textContent);
    const articles=[...document.querySelectorAll(".lesson")];
    const expected=new Map(), entries={};
    for (const article of articles) {
      expected.set(article.id,null);
      let section;
      for (const h of article.querySelectorAll("h2,h3")) {
        if (h.tagName==="H2") {
          section=h.id;
          expected.set(h.id,article.id);
        } else expected.set(h.id,section);
      }
    }
    if (data.children.length!==7 || articles.length!==25) throw Error("篇章数错误");
    const lessons=data.children.flatMap(part=>part.children);
    if (lessons.length!==25 || lessons.some((n,i)=>n.target!==articles[i].id))
      throw Error("导图与教材顺序不一致");
    function visit(n,key,parent) {
      const {label,target,children=[]}=n;
      if (!label.trim()) throw Error("空标题 "+key);
      if (target) {
        if (!expected.has(target) || expected.get(target)!==parent)
          throw Error("未知、重复或错挂的正文链接 "+target);
        if (document.getElementById(target).tagName==="H3" &&
            (!children.length || !children.every(c=>c.fact))) throw Error("缺少小节要点 "+target);
        expected.delete(target);
      }
      if (n.fact && (target || children.length || !parent)) throw Error("错误的要点层级 "+key);
      entries[key]={label,target:target||null,branch:children.length>0};
      children.forEach((child,i)=>visit(child,key+"-"+i,target||parent));
    }
    visit(data,"0",null);
    if (expected.size) throw Error("遗漏正文 "+[...expected.keys()].join(", "));
    return entries;
  });
}

async function geometry(page,entries) {
  await settle(page);
  const nodes=await page.locator(".map-node:visible").evaluateAll(elements=>elements.map(el=>{
    const {left,right,top,bottom}=el.getBoundingClientRect();
    return {key:el.dataset.key,left,right,top,bottom,
      link:el.querySelector("a.map-read")?.hash || "",
      open:el.querySelector("button.map-toggle")?.getAttribute("aria-expanded") || "",
      arrow:!!el.querySelector(".map-arrow")};
  }));
  const index=new Map(nodes.map(n=>[n.key,n]));
  assert.equal(index.size,nodes.length,"节点重复");
  for (const [i,n] of nodes.entries()) {
    const item=entries[n.key];
    assert.ok(item && n.right>n.left && n.bottom>n.top,n.key);
    assert.equal(n.link,item.target?"#"+item.target:"",item.label);
    if (item.branch) assert.ok(n.arrow && /^(true|false)$/.test(n.open),item.label);
    if (n.key!=="0") {
      const parent=index.get(n.key.slice(0,n.key.lastIndexOf("-")));
      assert.ok(parent?.open==="true" && parent.right<=n.left+0.5,"父子位置异常 "+item.label);
    }
    for (let j=0;j<i;j++) {
      const b=nodes[j];
      assert.ok(Math.min(n.right,b.right)<=Math.max(n.left,b.left)+0.5 ||
        Math.min(n.bottom,b.bottom)<=Math.max(n.top,b.top)+0.5,"节点重叠 "+n.key+" "+b.key);
    }
  }
  return nodes.length;
}

// Playwright 的 visible 只要求有尺寸。另查整个按钮在画布内且实际命中它。
async function reachable(page,selector) {
  const ok=await page.locator(selector).evaluate(e=>{
    const r=e.getBoundingClientRect(), s=document.querySelector("#map-stage").getBoundingClientRect();
    return r.left>=s.left-1 && r.top>=s.top-1 && r.right<=s.right+1 && r.bottom<=s.bottom+1 &&
      e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
  });
  assert.ok(ok,"无法直接点击 "+selector+" "+JSON.stringify(page.viewportSize()));
}

async function noBlank(page) {
  await settle(page);
  assert.ok(await page.evaluate(()=>{
    const s=document.querySelector("#map-stage").getBoundingClientRect();
    return [...document.querySelectorAll(".map-face")].some(n=>{
      const b=n.getBoundingClientRect();
      return Math.min(s.right,b.right)-Math.max(s.left,b.left)>=Math.min(44,b.width*.5) &&
        Math.min(s.bottom,b.bottom)-Math.max(s.top,b.top)>=Math.min(24,b.height*.5);
    });
  }),"平移或缩放后整张导图离屏");
}

async function connections(page) {
  const bad=await page.evaluate(()=>{
    const boxes=[...document.querySelectorAll(".map-node")].map(n=>{
      const {e:x,f:y}=new DOMMatrix(n.style.transform);
      return [x,x+n.offsetWidth,y,y+n.offsetHeight,n.dataset.key];
    });
    const paths=document.querySelectorAll("#map-lines path");
    if(paths.length!==boxes.length-1) throw Error("连线数量不匹配");
    for(const line of paths) {
      const len=line.getTotalLength(), r=line.getBBox();
      const near=boxes.filter(([l,b,t,d])=>l<r.x+r.width && b>r.x && t<r.y+r.height && d>r.y);
      for(let step=2;step<len-1;step+=3) {
        const {x,y}=line.getPointAtLength(step);
        for(const [l,b,t,d,key] of near) if(x>l+1&&x<b-1&&y>t+1&&y<d-1) return key;
      }
    }
    return "";
  });
  assert.ok(!bad,"连线穿过节点 "+bad);
}

async function keepSearch(page) {
  await page.fill("#map-search","航空货运");
  await page.press("#map-search","Enter");
  for(const id of ["more","more","more","less","less"]) {
    await settle(page);
    await reachable(page,".found .map-read");
    if(await page.isEnabled("#map-"+id)) await page.click("#map-"+id);
  }
  await settle(page);
  await reachable(page,".found .map-read");
}

async function reviewCards(page) {
  // 逐章翻到末张，核对实际渲染、顺序与翻章边界。退出后视口和学习记录应保持。
  const result=await page.evaluate(()=>{
    const el=id=>document.getElementById("map-card"+id);
    const dialog=el(""), prev=el("-prev"), next=el("-next");
    const snapshot=()=>[location.hash,document.querySelector("#map-world").style.transform,
      document.querySelector("#start").hash,document.querySelector("#status").textContent].join("|");
    const initial=snapshot();
    const tree=JSON.parse(document.getElementById("map-data").textContent);
    const collect=n=>n.fact?[n]:(n.children||[]).flatMap(collect);
    const buttons=document.querySelectorAll(".map-fact button");
    let i=0;
    for(const unit of tree.children.flatMap(part=>part.children)) {
      const cards=collect(unit);
      buttons[i].click();
      for(const [j,{label,card}] of cards.entries()) {
        const eq=el("-equation"), math=eq.querySelector("math");
        if(!dialog.open || buttons[i].textContent!==label ||
           el("-count").textContent!==((j+1)+" / "+cards.length) ||
           prev.disabled!==(j===0)||next.disabled!==(j===cards.length-1) ||
           el("-why").textContent!==card.why || el("-example").textContent!==card.example ||
           math?.querySelector("annotation")?.textContent.trim()!==card.tex ||
           math.querySelector("merror") || math.getBoundingClientRect().height<5 ||
           eq.scrollWidth>eq.clientWidth+1 || el("-body").scrollWidth>el("-body").clientWidth+1)
          throw Error("复习卡错位、内容错误或公式超宽 "+unit.num+" "+label+" "+eq.scrollWidth+"/"+eq.clientWidth);
        i++;
        if(!next.disabled) next.click();
      }
      el("-close").click();
    }
    if(dialog.open || buttons.length!==i || initial!==snapshot()) throw Error("翻卡改变了导图或学习进度");
    return i;
  });
  assert.equal(result,346);
  console.log("逐章复习卡、公式排版、算例、翻页边界及返回通过",result);
}

async function topics(page,narrow) {
  // 原标题、导图标题和公式都应能找回同一份教材中的小节。
  for(const [term,id] of [
    ["分清三个数的来源","ch14-s6"],["两个时钟","ch21-s4"],
    ["整数右端项","ch09-s8"],["Slater","ch05-s8"]
  ]) {
    await page.fill("#map-search",term);
    await page.press("#map-search","Enter");
    await settle(page);
    await reachable(page,'.found .map-read[href="#'+id+'"]');
  }
  for(const [term,id] of [
    ["未必是原整数问题","ch12-s7"],["F(q-1) <=","ch18-s8"],
    ["p max{V(k)","ch19-s7"],["L＝λW","cC-s4"],["λ＝(5b−1)/4","ch05-s11"]
  ]) {
    await page.fill("#map-search",term);
    await page.press("#map-search","Enter");
    await settle(page);
    await reachable(page,".map-fact.found .map-face");
    const key=await page.getAttribute(".map-fact.found","data-key");
    const parent=key.slice(0,key.lastIndexOf("-"));
    await reachable(page,node(parent)+' .map-read[href="#'+id+'"]');
    await reachable(page,node(parent)+" .map-arrow");
  }
  const source='.map-node:has(.map-read[href="#ch05-s11"])';
  const trigger=page.locator(".map-fact.found button");
  const old=await trigger.boundingBox();
  await trigger[narrow?"tap":"click"]();
  await page.waitForSelector("#map-card[open]");
  const text=await page.textContent("#map-card-example");
  if(narrow) await page.tap("#map-card-next");
  else await page.keyboard.press("ArrowRight");
  assert.notEqual(text,await page.textContent("#map-card-example"));
  if(narrow) await page.tap("#map-card-prev");
  else await page.keyboard.press("ArrowLeft");
  assert.equal(text,await page.textContent("#map-card-example"));
  if(narrow) await page.tap("#map-card-close");
  else await page.keyboard.press("Escape");
  await page.waitForSelector("#map-card",{state:"hidden"});
  await settle(page);
  const back=await trigger.boundingBox();
  assert.ok(Math.abs(old.x-back.x)<1 && Math.abs(old.y-back.y)<1,"退出卡片后导图位置改变");
  if(!narrow) {
    await page.press(source+" .map-toggle","ArrowRight");
    assert.ok(await page.locator(".map-fact button:focus").count(),"无法用方向键进入要点");
    await page.keyboard.press("ArrowRight");
    await page.waitForSelector("#map-card[open]");
    await page.keyboard.press("Escape");
    await page.waitForSelector("#map-card",{state:"hidden"});
    await page.keyboard.press("ArrowLeft");
    assert.ok(await page.locator(source+" .map-toggle:focus").count(),"无法返回要点所属小节");
  }
  await page.locator(source+" .map-read")[narrow?"tap":"click"]();
  await page.waitForSelector("#ch05-s11:visible");
  await page.goBack();
  await page.waitForSelector(".map-fact.found:visible");
  await settle(page);
  await reachable(page,".map-fact.found .map-face");
  await page.click("#map-reset");
  await settle(page);
  console.log("原文标题、概念与公式检索、要点定位及其原文往返通过");
}

async function desktop(page) {
  const before=await page.getAttribute("#start","href");
  const progress=await page.textContent("#status");
  await page.locator('a[href="#map"]:visible').first().click();
  await page.waitForSelector("#map-stage:visible");
  const entries=await inventory(page);
  const initial=await geometry(page,entries);
  assert.ok(initial>=8);
  const initialBox=await page.locator(node("0")).boundingBox();
  const stageBox=await page.locator("#map-stage").boundingBox();
  const startX=stageBox.x+40, startY=stageBox.y+50;
  await page.mouse.move(startX,startY);
  await page.mouse.down();
  await page.mouse.move(startX+80,startY+35,{steps:6});
  await page.mouse.up();
  const moved=await page.locator(node("0")).boundingBox();
  assert.ok(Math.abs(moved.x-initialBox.x-80)<2 && Math.abs(moved.y-initialBox.y-35)<2,"拖动画布失败");
  await page.click("#map-reset");
  await page.press(toggle("0"),"Enter");
  await settle(page);
  assert.equal(await count(page),1);
  await page.press(toggle("0"),"Space");
  await settle(page);
  assert.ok(await count(page)>=8);
  for (const key of ["0-0","0-0-0","0-0-0-0"]) {
    if (await page.getAttribute(toggle(key),"aria-expanded")==="true") {
      await page.click(toggle(key));
      await settle(page);
      assert.equal(await page.locator(node(key+"-0")+":visible").count(),0);
    }
    await page.click(node(key)+" .map-arrow");
    await page.waitForSelector(node(key+"-0")+":visible");
  }
  await geometry(page,entries);
  assert.equal(new URL(page.url()).hash,"#map");
  assert.equal(await page.getAttribute("#start","href"),before);
  assert.equal(await page.textContent("#status"),progress);

  const total=Object.keys(entries).length;
  for(let i=0;i<5 && await count(page)<total;i++) {
    await page.click("#map-more");
    await settle(page);
  }
  assert.equal(await geometry(page,entries),total);
  await reviewCards(page);
  await connections(page);
  await page.mouse.move(stageBox.x+100,stageBox.y+100);
  await page.mouse.wheel(7500,30000);
  await page.waitForTimeout(110);
  await noBlank(page);
  await page.click("#map-less");
  await settle(page);
  assert.ok(await count(page)<total,"收起一层未生效");
  await page.click("#map-fit");
  await settle(page);
  const rootWidth=async()=> (await page.locator(node("0")).boundingBox()).width;
  const small=await rootWidth();
  await page.click("#map-plus");
  await settle(page);
  const large=await rootWidth();
  assert.ok(large>small);
  await page.click("#map-minus");
  await settle(page);
  assert.ok(await rootWidth()<large);
  await page.click("#map-reset");
  await settle(page);
  await keepSearch(page);
  await page.click("#map-reset");
  await settle(page);
  console.log("逐层展开与收起、缩放、层级和防重叠通过",total,"个节点");

  const query="Python 排列枚举";
  const [key,item]=Object.entries(entries).find(([,n])=>n.label.includes(query));
  await page.fill("#map-search",query);
  await page.press("#map-search","Enter");
  const link=page.locator(node(key)+" a.map-read");
  await link.waitFor();
  await settle(page);
  const pos=await link.boundingBox();
  const stage=await page.locator("#map-stage").boundingBox();
  assert.ok(pos.x>=stage.x-1 && pos.y>=stage.y-1 && pos.x+pos.width<=stage.x+stage.width+1 &&
    pos.y+pos.height<=stage.y+stage.height+1,"搜索未将正文入口移入画布");
  await link.click();
  await page.waitForSelector("#"+item.target+":visible");
  assert.equal(new URL(page.url()).hash,"#"+item.target);
  await page.goBack();
  await link.waitFor();
  await settle(page);
  const back=await link.boundingBox();
  assert.ok(Math.abs(pos.x-back.x)<3 && Math.abs(pos.y-back.y)<3,"返回后定位丢失");
  await topics(page,false);
  await page.click("#map-to-book");
  await page.waitForSelector("#home:visible");
  console.log("键盘、搜索、正文跳转、历史返回和学习记录隔离通过");
}

// 分页执行实际的往返跳转，避免在单个文档内触发浏览器历史记录限流。
async function destinations(browser) {
  const ctx=await browser.newContext({reducedMotion:"reduce"});
  try {
    let total, visited=0;
    for(let start=0;total===undefined||start<total;start+=35) {
      const p=await ctx.newPage();
      await p.goto(url+"#map");
      const result=await p.evaluate(async start=>{
        const more=document.querySelector("#map-more");
        for(let i=0;i<5&&!more.disabled;i++) more.click();
        const links=[...document.querySelectorAll(".map-read")];
        function jump(action) {
          return new Promise((resolve,reject)=>{
            const timer=setTimeout(()=>reject(Error("导图跳转超时 "+location.hash)),3500);
            addEventListener("hashchange",()=>{clearTimeout(timer);resolve();},{once:true});
            action();
          });
        }
        const subset=links.slice(start,start+35);
        for(const a of subset) {
          await jump(()=>a.click());
          const y=document.querySelector(a.hash).getBoundingClientRect().top;
          if(location.hash!==a.hash||y<document.querySelector("header").offsetHeight-1||y>=innerHeight)
            throw Error("正文落点错误 "+a.hash+" "+y);
          await jump(()=>{location.hash="map";});
          if(!a.getClientRects().length) throw Error("返回后分支丢失 "+a.hash);
        }
        return [links.length,subset.length];
      },start);
      total=result[0]; visited+=result[1];
      await p.close();
    }
    assert.ok(visited===total && total>300);
    console.log("导图到原文逐项往返通过",visited,"个正文入口");
  } finally {await ctx.close();}
}

// Chrome 的触控协议提供两根独立的触点，验证实际的 pointer 事件序列。
async function gestures(page) {
  const client=await page.context().newCDPSession(page);
  const send=(type,points)=>client.send("Input.dispatchTouchEvent",{
    type,touchPoints:points.map(([x,y],id)=>({x,y,id}))
  });
  const box=await page.locator("#map-stage").boundingBox();
  const x=box.x+box.width/2, y=box.y+box.height/2;
  const arrow=()=>page.locator(node("0")+" .map-arrow").boundingBox();
  const pinch=async(start,end)=>{
    const pair=r=>[[x-r,y],[x+r,y]];
    await send("touchStart",pair(start));
    for(let i=1;i<=8;i++) await send("touchMove",pair(start+(end-start)*i/8));
    await send("touchEnd",[]);
    await noBlank(page);
  };
  const initial=await arrow();
  await pinch(40,80);
  assert.ok(Math.abs((await arrow()).width/initial.width-2)<.04);
  await pinch(80,40);
  const before=await arrow();
  assert.ok(Math.abs(before.x-initial.x)<2 && Math.abs(before.y-initial.y)<2,"缩放中心漂移");
  assert.equal(await page.evaluate(()=>visualViewport.scale),1);
  const px=before.x+before.width/2,py=before.y+before.height/2;
  await send("touchStart",[[px,py]]);
  for(let i=1;i<=8;i++) await send("touchMove",[[px+10*i,py+3*i]]);
  await send("touchEnd",[]);
  await settle(page);
  const after=await arrow();
  assert.ok(Math.abs(after.x-before.x-80)<2 && Math.abs(after.y-before.y-24)<2,"触控拖动漂移");
  assert.equal(await count(page),8,"从按钮起拖导致误触");
  await client.detach();
}

async function mobile(page) {
  await page.waitForSelector("#map-stage:visible");
  await settle(page);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  const root=node("0")+" .map-arrow";
  await page.tap(root);
  await settle(page);
  assert.equal(await count(page),1);
  await page.tap(root);
  await page.waitForSelector(node("0-0")+":visible");
  const first=toggle("0-0");
  const old=await page.getAttribute(first,"aria-expanded");
  await page.tap(first);
  await settle(page);
  assert.equal(await page.getAttribute(first,"aria-expanded"),old==="true"?"false":"true");
  assert.equal(new URL(page.url()).hash,"#map");
  const arrow=k=>node(k)+" .map-arrow";
  const tap=async selector=>{await page.tap(selector);await settle(page);};
  const resize=async(width,height)=>{await page.setViewportSize({width,height});await settle(page);};
  await reachable(page,arrow("0-0"));
  for(const k of ["0-0-0","0-0-0-2"]) {
    await tap(arrow(k));
    await reachable(page,arrow(k));
  }
  const leaf='.map-read[href="#ch01-s11"]';
  await reachable(page,leaf);
  await page.tap(leaf);
  await page.waitForSelector("#ch01-s11:visible");
  const heading=await page.locator("#ch01-s11").boundingBox();
  assert.ok(heading.y>=(await page.locator("header").boundingBox()).height && heading.y<812);
  await resize(375,759);
  await page.goBack();
  await page.waitForSelector("#map-stage:visible");
  for(const [w,h] of [[375,759],[812,375],[375,812]]) {
    await resize(w,h);
    await reachable(page,leaf);
  }
  await tap("#map-reset");
  await tap("#map-more");
  await resize(375,754);
  await reachable(page,'.map-read[href="#ch01"]');
  await tap("#map-reset");
  await keepSearch(page);
  for(const [w,h] of [[320,568],[375,812],[430,932],[568,320],[844,390]]) {
    await resize(w,h);
    await tap("#map-reset");
    if(engine==="chromium") {
      await gestures(page);
      await tap("#map-reset");
    }
    await reachable(page,arrow("0-0"));
    await tap(arrow("0-0"));
    await reachable(page,arrow("0-0"));
    await reachable(page,arrow("0-0-0"));
    await tap(arrow("0-0"));
    if(w>h) continue;
    await tap(arrow("0-6"));
    await reachable(page,arrow("0-6"));
    await tap(arrow("0-6-0"));
    await reachable(page,arrow("0-6-0"));
    for(let i=0;i<6;i++) await reachable(page,node("0-6-0-"+i)+" .map-read");
    await tap(arrow("0-6-0"));
    assert.equal(await page.locator(node("0-6-0-0")).count(),0);
  }
  await resize(320,568);
  await topics(page,true);
  await tap("#map-reset");
  for(let i=0;i<4 && await page.isEnabled("#map-more");i++) await tap("#map-more");
  await geometry(page,await inventory(page));
  await reviewCards(page);
  await connections(page);
  await tap("#map-fit");
  for(const id of ["scale","plus","plus","plus","plus","plus"]) {
    await tap("#map-"+id);
    await noBlank(page);
  }
  console.log("窄屏箭头、搜索、横竖屏切换、短屏定位及返回原分支通过");
  if(engine==="chromium") console.log("五种手机视口的单指拖动和双指缩放通过");
}

(async()=>{
  const browser=await require("playwright")[engine].launch({
    headless:true, executablePath:process.env.BROWSER_EXECUTABLE || undefined,
    channel:engine==="chromium" ? process.env.BROWSER_CHANNEL : undefined
  });
  console.log(engine,browser.version(),url.startsWith("file:")?"离线导图":url);
  try {
    for(const narrow of [false,true]) {
      const ctx=await browser.newContext({reducedMotion:"reduce",hasTouch:narrow,
        isMobile:narrow && engine!=="firefox",deviceScaleFactor:narrow?2:1,
        viewport:narrow?{width:375,height:812}:{width:1440,height:900}});
      const errors=[];
      ctx.on("page",p=>p.on("pageerror",err=>errors.push(err.message)));
      const page=await ctx.newPage();
      page.setDefaultTimeout(7000);
      await page.goto(url+(narrow?"#map":"#home"));
      ctx.on("request",r=>errors.push("意外网络请求 "+r.url().slice(0,120)));
      page.on("websocket",s=>errors.push("意外连接 "+s.url()));
      await (narrow ? mobile : desktop)(page);
      assert.equal(ctx.pages().length,1,"导图意外打开新页面");
      assert.deepEqual(errors,[]);
      await ctx.close();
    }
    if(engine==="chromium") await destinations(browser);
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
