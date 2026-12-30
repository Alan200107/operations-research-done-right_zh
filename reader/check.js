(() => {
  "use strict";
  const button = document.querySelector("#run"), status = document.querySelector("#status");
  const progress = document.querySelector("progress"), report = document.querySelector("#report");
  const stage = document.querySelector("#stage");
  const testKey = "operations-research-zh-check-v2";
  const note = "容量 12 小时 <b>临界点</b>";
  const groups = [["home", "setup", "resources", "record"], ["fast","challenge"]];
  for (let i = 1; i <= 22; i += 5) {
    groups.push(Array.from({length:Math.min(5,23-i)}, (_, j) => "ch" + String(i + j).padStart(2, "0")));
  }
  groups.push(["cA", "cB", "cC"]);
  const widths = [320, 390, 1360];

  function clearTest() {
    stage.replaceChildren();
    localStorage.removeItem(testKey);
    for (const id of ["last", "night", ...groups.slice(1).flat()]) {
      localStorage.removeItem(testKey + ":" + id);
    }
  }

  function require(ok, message) {
    if (!ok) throw Error(message);
  }
  function line(text, failed = false) {
    const item = document.createElement("li");
    item.textContent = text;
    if (failed) item.className = "error";
    report.append(item);
  }

  // 同一时刻只保留一份教材。只在教材主动确认隔离后，才允许操作它的页面。
  async function openReader(width = 1360) {
    const frame = document.createElement("iframe");
    frame.width = width;
    frame.height = 850;
    frame.title = "正在检查的阅读版";
    frame.tabIndex = -1;
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(Error("教材加载超时")), 30000);
      frame.onload = () => { clearTimeout(timer); resolve(); };
      frame.src = "../index.html?reader-check#home";
      stage.replaceChildren(frame);
    });
    const doc = frame.contentDocument;
    require(doc?.documentElement.hasAttribute("data-reader-check"),
      "未确认隔离模式。请从与教材同源的站点打开检查页，确认两个版本已同步。");
    require(doc.documentElement.classList.contains("ready"), "阅读版脚本未完成初始化");
    require(doc.defaultView.innerWidth === width, "测试窗口未达到 " + width + " 像素");
    return doc;
  }

  function input(node, value) {
    node.value = value;
    node.dispatchEvent(new node.ownerDocument.defaultView.Event("input", {bubbles:true}));
  }

  function interactions(doc) {
    let options = 0;
    for (const quiz of doc.querySelectorAll(".quiz")) {
      const keys = quiz.nextElementSibling.querySelectorAll("ol > li");
      [...quiz.children].forEach((li, i) => {
        const key = keys[i].textContent.trim()[0], output = li.querySelector("output");
        for (const b of li.querySelectorAll("button")) {
          b.click();
          require(output.textContent === (b.textContent === key ? "正确" : "再想一想"),
            quiz.closest("article").id + " 第 " + (i + 1) + " 题反馈不符");
          b.click();
          require(!output.textContent, "无法撤销判断题选项");
          options++;
        }
      });
    }
    require(options === 132, "判断题选项数量异常 " + options);
    const answers = doc.querySelectorAll("details");
    for (const d of answers) {
      d.open = false;
      d.querySelector("summary").click();
      require(d.open && d.children.length > 1, "折叠区无法展开");
    }
    for (const [id, value, expected] of [
      ["ch05", 3.3, "B 权重 0.325"], ["ch05", 6, "载荷 (1, 1)　1.000"],
      ["ch05", 4, "[0.500, 1.000]"], ["ch05", 4, "收益乘子 0.3750"],
      ["ch14", 8, "下界 41.00"], ["ch04", 12, "成本 24 元"], ["ch09", 2, "整数成本 2"], ["ch18", 7, "平均损失 4"],
      ["ch19", 70, "留到明天"], ["ch20", 8, "期望成本 18"]
    ]) {
      input(doc.getElementById(id + "-range"), value);
      require(doc.querySelector("#" + id + " .lab output").textContent.includes(expected), id + " 算例计算有误");
    }
    const before = doc.getElementById("status").textContent;
    for (const [id, answer] of [["lp-gate",32],["match-gate",1]]) {
      const form=doc.getElementById(id);
      input(form.querySelector("input"),answer);
      form.requestSubmit();
      require(form.querySelector("output").textContent.includes("数值正确"),"诊断题反馈有误");
    }
    const checks = [...doc.querySelectorAll("#rubric input")];
    const score = doc.querySelector("#rubric output");
    require(checks.length === 5, "面试评分项不齐");
    for (const box of checks) box.click();
    require(score.textContent.includes("待补练"), "仅勾选不能通过面试");
    const bounds = doc.querySelectorAll("#interview-bounds input");
    [2,3,3].forEach((v,i)=>input(bounds[i],v));
    require(score.textContent.includes("待补练"), "方案未达到下界");
    input(bounds[2],2);
    require(score.textContent.includes("5 / 5") && score.textContent.includes("通过"), "面试总分有误");
    checks[1].click();
    require(score.textContent.includes("待补练"), "漏查独立验解");
    require(doc.getElementById("status").textContent === before, "诊断或面试改动了章节进度");
    line("判断题 " + options + " 个选项及撤销、" + answers.length + " 个折叠区、7 个滑块、两道诊断及模拟面试评分通过");
  }

  async function mindmap() {
    const doc=await openReader(), win=doc.defaultView;
    const before=doc.getElementById("start").hash;
    await new Promise((resolve,reject)=>{
      const timer=setTimeout(()=>reject(Error("导图入口超时")),4000);
      win.addEventListener("hashchange",()=>{clearTimeout(timer);resolve();},{once:true});
      doc.querySelector(".map-entry").click();
    });
    const root=doc.querySelector("#map-nodes button");
    require(root && root.getAttribute("aria-expanded")==="true","未显示根节点");
    root.querySelector(".map-arrow").click();
    require(doc.querySelectorAll(".map-node").length===1,"未能收起全图");
    root.click();
    const more=doc.getElementById("map-more");
    for(let i=0;i<5&&!more.disabled;i++) more.click();
    const nodes=doc.querySelectorAll(".map-node"), links=doc.querySelectorAll("a.map-read");
    const targets=new Set([...doc.querySelectorAll(".lesson,.lesson h2,.lesson h3")].map(n=>n.id));
    for(const a of links) require(targets.delete(a.hash.slice(1)),"未知或重复的导图目标 "+a.hash);
    require(!targets.size && more.disabled,"导图缺少正文入口");
    const triggers=doc.querySelectorAll(".map-fact button"), card=doc.getElementById("map-card");
    require(triggers.length===346,"复习卡入口不齐");
    triggers[0].click();
    require(card.open && card.querySelector("math") && card.querySelector("#map-card-why").textContent,"复习卡缺失");
    const example=doc.getElementById("map-card-example").textContent;
    doc.getElementById("map-card-next").click();
    require(example && example!==doc.getElementById("map-card-example").textContent,"复习卡翻页失败");
    doc.getElementById("map-card-close").click();
    require(!card.open,"复习卡关闭失败");
    require(doc.getElementById("start").hash===before,"展开导图改变了阅读记录");
    line("思维导图 "+nodes.length+" 个节点、"+links.length+" 个正文入口、"+triggers.length+" 张复习卡及翻页通过");
  }

  async function records() {
    clearTest();
    const doc = await openReader(390);
    const target = doc.querySelector("#ch01 .sub a").hash;
    const win = doc.defaultView;
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(Error("章节深链超时")), 4000);
      win.addEventListener("hashchange", () => { clearTimeout(timer); resolve(); }, {once:true});
      win.location.hash = target;
    });
    require(doc.querySelector(target).getClientRects().length, "章节深链未显示");
    input(doc.querySelector("#ch01 textarea"), note);
    input(doc.querySelector("#ch01 input[type=number]"), 91);
    doc.querySelector("#ch01 input[type=checkbox]").click();
    doc.querySelector("#ch01 .picks button:nth-child(2)").click();
    require(doc.getElementById("warning").hidden, "浏览器不允许持久保存测试记录");

    const next = await openReader();
    require(next.querySelector("#ch01 textarea").value === note, "笔记没有恢复");
    require(next.querySelector("#ch01 input[type=number]").value === "91", "用时没有恢复");
    require(next.querySelector("#ch01 input[type=checkbox]").checked &&
      next.querySelector("progress").value === 1, "完成进度没有恢复");
    require(next.querySelector("#ch01 .picks button:nth-child(2)").getAttribute("aria-pressed") === "true" &&
      next.querySelector("#ch01 .picks output").textContent === "正确", "判断题答案没有恢复");
    require(next.querySelector("#start").hash === "#ch01", "继续阅读位置有误");
    line("章节深链、笔记、用时、完成进度、判断题与继续阅读通过");
  }

  button.onclick = async () => {
    button.disabled = true;
    report.replaceChildren();
    progress.value = 0;
    progress.max = groups.length + widths.length + 3;
    status.classList.remove("error");
    status.textContent = "正在确认隔离模式…";
    const targets = new Set(), start = performance.now();
    let count = 0, failures = 0, isolated = false;
    async function step(name, action) {
      status.textContent = "正在检查" + name + "…";
      try {
        await action();
      } catch (error) {
        line(name + "未通过 · " + error.message, true);
        failures++;
      }
      progress.value++;
    }
    try {
      await openReader();
      isolated = true;
      clearTest();
      require(typeof checkLinks === "function" && typeof checkMath === "function", "未加载公共检查脚本");
      for (const sections of groups) {
        const title = sections[0] === "home" ? "首页及工具页" : sections[0] + " 至 " + sections.at(-1);
        await step(title, async () => {
          const result = await checkLinks(await openReader(), sections);
          count += result.count;
          result.targets.forEach(t => targets.add(t));
          require(!result.errors.length, result.errors.join("\n"));
          require(result.count > 0, "没有检查到站内链接");
        });
      }
      line("站内链接 " + count + " 个，覆盖 " + targets.size + " 个目标");
      for (const width of widths) {
        await step(width + " 像素布局", async () => {
          const result = checkMath(await openReader(width));
          require(!result.errors.length, result.errors.join("\n"));
          require(result.count > 0, "没有检查到公式");
          line(width + " 像素 · " + result.count + " 条公式通过，" + result.scrollable + " 条可横向滚动");
        });
      }
      await step("答题与交互", async () => interactions(await openReader()));
      await step("思维导图", mindmap);
      await step("存档恢复", records);
    } catch (error) {
      line(error.message, true);
      failures++;
    } finally {
      stage.replaceChildren();
      if (isolated) {
        try { clearTest(); }
        catch { line("无法清除临时存档，请检查站点存储权限。", true); failures++; }
      }
      const elapsed = ((performance.now() - start) / 1000).toFixed(1);
      status.classList.toggle("error", failures > 0);
      status.textContent = (failures ? failures + " 项未通过" : "全部通过") + " · 用时 " + elapsed + " 秒";
      button.disabled = false;
      button.textContent = "重新检查";
    }
  };
})();
