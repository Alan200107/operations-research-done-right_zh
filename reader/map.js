(() => {
  "use strict";
  const get = id => document.getElementById("map-"+id);
  const stage=get("stage"), world=get("world"), nodes=get("nodes"), lines=get("lines");
  const search=get("search"), trail=get("trail"), all=[], expanded=new Set();
  const svgNS="http://www.w3.org/2000/svg";
  const icon = path => {
    const svg=document.createElementNS(svgNS,"svg"), p=document.createElementNS(svgNS,"path");
    svg.setAttribute("viewBox","0 0 24 24"); svg.setAttribute("aria-hidden","true");
    p.setAttribute("d",path); svg.append(p);
    return svg;
  };
  const el=(tag,cls,text)=>{
    const item=document.createElement(tag);
    if(cls) item.className=cls;
    if(text) item.textContent=text;
    return item;
  };
  function tree(data,key="0",parent=null,level=0) {
    const {label,num,target,alias,fact,card}=data;
    const n={label,num,target,alias,fact,card,key,parent,level};
    all.push(n);
    n.kids=(data.children||[]).map((child,i)=>tree(child,key+"-"+i,n,level+1));
    return n;
  }
  const root=tree(JSON.parse(get("data").textContent));
  let shown=[], selected=root, found=null, width=0, height=0, vw=0, vh=0;
  let scale=1, tx=0, ty=0, initialized=false, automatic=true;
  const mobile=()=>stage.clientWidth<=680;
  const touch=()=>matchMedia("(pointer: coarse)").matches;
  const clamp=(x,a,b)=>Math.max(a,Math.min(x,b));

  // 卡片在画布之外排版，不跟随导图缩放，也不改动分支和学习记录。
  const dialog=get("card"), formula=get("card-equation"), equations=JSON.parse(get("math").textContent);
  const prevCard=get("card-prev"), nextCard=get("card-next");
  let deck=[], page=0, unitName="";
  function fitEquation() {
    const math=formula.firstElementChild;
    if(!dialog.open || !math) return;
    math.style.fontSize="";
    const room=formula.clientWidth-6;
    if(math.scrollWidth>room) {
      const base=parseFloat(getComputedStyle(math).fontSize);
      math.style.fontSize=Math.max(16,Math.floor(base*room/math.scrollWidth))+"px";
    }
    formula.scrollLeft=0;
  }
  new ResizeObserver(fitEquation).observe(formula);
  function flip(index) {
    const n=deck[index];
    if(!n) return;
    page=index;
    const section=n.parent, number=section.num||section.parent.num;
    const part=number ? (number.includes(".")?number:"第 "+number+" 步") : "实验";
    get("card-section").textContent="复习卡　"+unitName+"  /  "+part;
    get("card-title").textContent=section.label;
    // 只插入构建时由 Pandoc 生成的 MathML。解释和例子均按纯文本显示。
    formula.innerHTML=equations[n.card.tex];
    get("card-why").textContent=n.card.why;
    get("card-example").textContent=n.card.example;
    get("card-count").textContent=(index+1)+" / "+deck.length;
    const active=document.activeElement;
    prevCard.disabled=index===0;
    nextCard.disabled=index===deck.length-1;
    if(!dialog.open) dialog.showModal();
    if(active===prevCard&&prevCard.disabled) nextCard.focus();
    if(active===nextCard&&nextCard.disabled) prevCard.focus();
    get("card-body").scrollTop=0;
    fitEquation();
  }
  function review(n) {
    let unit=n;
    while(unit.level>2) unit=unit.parent;
    unitName=/^\d+$/.test(unit.num)?"第 "+unit.num+" 章":(unit.num==="B"?"案例 ":"项目 ")+unit.num;
    deck=all.filter(item=>item.card && item.key.startsWith(unit.key+"-"));
    flip(deck.indexOf(n));
  }
  prevCard.onclick=()=>flip(page-1);
  nextCard.onclick=()=>flip(page+1);
  get("card-close").onclick=()=>dialog.close();
  dialog.onclick=e=>{
    if(e.target!==dialog) return;
    const r=dialog.getBoundingClientRect();
    if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) dialog.close();
  };
  dialog.onkeydown=e=>{
    if(e.altKey||e.ctrlKey||e.metaKey) return;
    if(e.key==="ArrowRight"||e.key==="ArrowLeft") {
      e.preventDefault();
      flip(page+(e.key==="ArrowRight"?1:-1));
    }
  };
  dialog.onclose=()=>{if(!dialog.open) formula.replaceChildren();};

  function create(n) {
    const node=n.element=el("div","map-node"), face=el("div","map-face");
    node.dataset.key=n.key; node.dataset.level=n.level;
    if(n.fact) node.classList.add("map-fact");
    node.append(face);
    const branch=n.kids.length>0;
    const title=el(branch||n.card?"button":"span",branch?"map-toggle":"map-label");
    if(n.num) title.append(el("span","map-num",n.num));
    title.append(el("span","",n.label));
    face.append(title);
    if(n.card) {
      n.trigger=title;
      title.setAttribute("aria-haspopup","dialog");
      title.setAttribute("aria-controls","map-card");
      title.title="查看公式、直观理解和应用例子";
      title.append(icon("m9 5 7 7-7 7"));
      title.onclick=()=>review(n);
    }
    if(branch) {
      const arrow=el("span","map-arrow");
      arrow.append(icon("m9 5 7 7-7 7"));
      title.append(arrow);
      n.button=title;
      title.onclick=()=>toggle(n);
    }
    if(n.target) {
      const a=el("a","map-read");
      a.href="#"+n.target;
      a.title="阅读原文 · "+n.label;
      a.setAttribute("aria-label",a.title);
      a.append(icon("M12 6c-3-2-7-2-10-1v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1v14"));
      // 在原文中旋转屏幕或收起地址栏后，返回时仍需看得到这个入口。
      a.onclick=e=>{
        if(!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey) crumbs(n);
      };
      face.append(a); n.link=a;
    }
    if(n.parent) {
      n.path=document.createElementNS(svgNS,"path");
      n.path.setAttribute("stroke",n.fact?"#bdaae2":["","#a8b4ff","#aac1e4","#8fceb5","#e2bb94"][n.level]);
      n.path.setAttribute("stroke-width","1.6");
    }
    node.onkeydown=e=>{
      if(e.altKey||e.metaKey||e.ctrlKey) return;
      const i=shown.indexOf(n);
      let next;
      switch(e.key) {
        case "ArrowRight":
          if(n.card) review(n);
          else if(n.kids.length && !expanded.has(n)) toggle(n);
          else next=n.kids[0];
          break;
        case "ArrowLeft":
          if(expanded.has(n)) toggle(n);
          else next=n.parent;
          break;
        case "ArrowUp": next=shown[i-1]; break;
        case "ArrowDown": next=shown[i+1]; break;
        default: return;
      }
      e.preventDefault();
      if(next) (next.button||next.link||next.trigger).focus({preventScroll:true});
    };
    node.onfocusin=e=>{
      if(e.target.matches(":focus-visible") && !within(n)) center(n);
    };
  }

  // 同一列使用真实文字宽度。相邻子树比较每一列的上下边界，
  // 只有两边都占用的列才需要留空，避免单独展开一支拉散整张图。
  function arrange(n) {
    const top=[], bottom=[];
    for (const c of n.visible) {
      const child=arrange(c);
      c.offset=Math.max(0,...child.top.slice(0,bottom.length).map((y,i)=>
        bottom[i]+(vh<330 ? 10 : n.level+i===0 ? 19 : 14)-y));
      child.top.forEach((y,i)=>{
        if(top[i]===undefined) top[i]=c.offset+y;
        bottom[i]=c.offset+child.bottom[i];
      });
    }
    const middle=(n.visible.at(-1)?.offset||0)/2;
    n.visible.forEach(c=>c.offset-=middle);
    return {top:[-n.h/2,...top.map(y=>y-middle)],bottom:[n.h/2,...bottom.map(y=>y-middle)]};
  }
  function layout() {
    vw=stage.clientWidth; vh=stage.clientHeight;
    const list=[];
    function visit(n) {
      list.push(n);
      n.visible=expanded.has(n) ? n.kids : [];
      n.visible.forEach(visit);
    }
    visit(root);
    const active=new Set(list);
    for(const n of shown) if(!active.has(n)) {
      n.element.remove(); n.path?.remove();
    }
    shown=list;
    let prev=null;
    for(const n of shown) {
      if(!n.element) create(n);
      const before=prev ? prev.nextSibling : nodes.firstChild;
      if(n.element!==before) nodes.insertBefore(n.element,before);
      prev=n.element;
      if(n.path&&!n.path.parentNode) lines.append(n.path);
      if(n.button) {
        n.button.setAttribute("aria-expanded",String(expanded.has(n)));
        n.button.title=(expanded.has(n)?"收起":"展开")+" · "+n.label;
      }
      n.element.classList.toggle("found",n===found);
    }
    const columns=[];
    for(const n of shown) {
      n.w=n.element.offsetWidth; n.h=n.element.offsetHeight;
      // 要点没有独立锚点，展示它时把所属小节的书本与收起箭头留在屏幕内。
      n.controls=n.kids[0]?.fact ? n.w-n.link.offsetLeft :
        n.element.querySelector(".map-arrow")?.offsetWidth||0;
      columns[n.level]=Math.max(columns[n.level]||0,n.w);
    }
    const gap=mobile()?24:76, x=[0];
    columns.forEach((w,i)=>x.push(x[i]+w+gap));
    width=x.at(-1)-gap;
    const {top,bottom}=arrange(root);
    const min=Math.min(...top);
    height=Math.max(...bottom)-min;
    for(const n of shown) {
      const p=n.parent;
      // 小屏将已展开分支的箭头贴近下一列，避免同列的长标题把它挤出屏幕。
      n.x=x[n.level]+(mobile()&&n.visible.length ? columns[n.level]-n.w : 0);
      n.y=p ? p.y+n.offset : -min;
      n.element.style.transform=`translate(${n.x}px,${n.y-n.h/2}px)`;
      if(!p) continue;
      // 只在两列之间弯曲，较短的节点用水平线接到列边界。
      const right=x[n.level], left=right-gap, half=gap*.48;
      n.path.setAttribute("d",`M${p.x+p.w} ${p.y}H${left} C${left+half} ${p.y},${right-half} ${n.y},${right} ${n.y}H${n.x}`);
    }
    get("more").disabled=!shown.some(n=>n.kids.length&&!expanded.has(n));
    get("less").disabled=!expanded.has(root);
  }

  const within=n=>tx+n.x*scale>=5 && tx+(n.x+n.w)*scale<=vw-5 &&
    ty+(n.y-n.h/2)*scale>=5 && ty+(n.y+n.h/2)*scale<=vh-5;
  function nearest() {
    let closest=root, best=Infinity;
    for(const n of shown) {
      const dx=tx+(n.x+n.w/2)*scale-vw/2, dy=ty+n.y*scale-vh/2;
      const d=dx*dx+dy*dy;
      if(d<best) {best=d; closest=n;}
    }
    return closest;
  }
  function keepVisible(n,margin=10) {
    // 若放大后的节点本身超过屏幕，只移动到露出足够内容，保留手动缩放。
    const dx=Math.min(margin,(vw-n.w*scale)/2), dy=Math.min(margin,(vh-n.h*scale)/2);
    tx=clamp(tx,dx-n.x*scale,vw-dx-(n.x+n.w)*scale);
    ty=clamp(ty,dy-(n.y-n.h/2)*scale,vh-dy-(n.y+n.h/2)*scale);
  }
  function inView(n) {
    const x=tx+n.x*scale,y=ty+n.y*scale;
    const visible=Math.min(vw,x+n.w*scale)-Math.max(0,x);
    return visible>=Math.min(vw/3,n.w*scale*.6) && Math.abs(y-vh/2)<=Math.max(0,(vh-n.h*scale)/2);
  }
  function paint(smooth=true) {
    const mx=Math.min(55,width*scale/2), my=Math.min(50,height*scale/2);
    tx=clamp(tx,mx-width*scale,vw-mx);
    ty=clamp(ty,my-height*scale,vh-my);
    // 树的包围矩形有大块空角。手势结束后按实际节点限位，而非只检查矩形。
    if(!pointers.size && !shown.some(inView)) keepVisible(nearest(),Math.min(vw,vh)*.22);
    world.classList.toggle("smooth",smooth);
    world.style.transform=`translate(${tx}px,${ty}px) scale(${scale})`;
    get("scale").textContent=(scale<.01?(scale*100).toFixed(1):Math.round(scale*100))+"%";
    get("plus").disabled=scale>=2.5; get("minus").disabled=scale<=minScale();
  }
  function zoom(next,x=vw/2,y=vh/2,smooth=true) {
    automatic=false;
    next=clamp(next,minScale(),2.5);
    tx=x-(x-tx)*next/scale; ty=y-(y-ty)*next/scale;
    scale=next; paint(smooth);
  }
  function minScale() {
    return Math.min(.012,Math.max(1,vh-36)/height);
  }
  function fitScale() {
    const pad=mobile()?22:76;
    return clamp(Math.min((vw-pad)/width,(vh-36)/height),minScale(),1);
  }
  function fit(smooth=true,initial=false) {
    automatic=true;
    scale=fitScale();
    // 横屏首开仍要看清首篇和根节点。「适应屏幕」按钮则始终展示全图。
    if(initial) scale=Math.max(scale,Math.min(.82,(vw-18)/width));
    tx=(vw-width*scale)/2; ty=(vh-height*scale)/2;
    if(initial && height*scale>vh) {
      ty=Math.min(12,vh-8-(root.y+root.h/2)*scale);
    }
    paint(smooth);
  }
  function crumbs(n) {
    selected=n;
    trail.replaceChildren();
    const items=[];
    // 要点本身已在画布上。路径末尾保留它的出处，窄屏也能读到小节名。
    for(let item=n.fact?n.parent:n;item;item=item.parent) items.unshift(item);
    for(const item of items) {
      const b=el("button");
      b.append(el("span","",item.num?.includes(".")?item.num+" "+item.label:item.label));
      b.title="定位到"+item.label;
      b.onclick=()=>center(item);
      if(item!==root) trail.append(el("span","","›"));
      trail.append(b);
    }
    trail.hidden=n===root;
    get("help").hidden=!trail.hidden;
    trail.scrollLeft=trail.scrollWidth;
  }
  function center(n) {
    crumbs(n);
    if(automatic && fitScale()>=.82 && found===n) return fit();
    if(n.fact) {
      reveal(n.parent,tx+n.parent.x*scale,vh/2);
      if(!within(n)) {keepVisible(n);paint();}
      return;
    }
    scale=Math.min(Math.max(1,scale),(vw-26)/n.w);
    tx=vw/2-(n.x+n.w/2)*scale; ty=vh/2-n.y*scale;
    paint();
  }
  // 点击展开后尽量保留原位置，窄屏优先把下一列放进视口。
  function reveal(n,wasX,wasY) {
    if(automatic && fitScale()>=.82) return fit();
    const group=n.visible.length?n.visible:[n];
    const a=group[0], b=group.at(-1);
    const right=Math.max(...group.map(c=>c.x+c.w));
    const edge=mobile()?10:22, pad=vh<330?8:16;
    const both=(vw-2*edge)/(right-n.x);
    const arrowLeft=n.visible.length ? n.x+n.w-n.controls : n.x;
    const y1=a.y-a.h/2, y2=b.y+b.h/2;
    const vertical=(vh-2*pad)/(y2-y1);
    // 至少保留父节点的整个收起箭头、下一列文字与右侧按钮。
    if(automatic) scale=1;
    scale=Math.min(Math.max(.82,scale),(vw-2*edge)/(right-arrowLeft));
    if(both>=.82) scale=Math.min(scale,both);
    if(vertical>=.8) scale=Math.min(scale,vertical);
    tx=wasX-n.x*scale; ty=wasY-n.y*scale;
    const left=scale<=both?n.x:arrowLeft;
    tx=clamp(tx,edge-left*scale,vw-edge-right*scale);
    if(mobile() && n!==root) ty=vh/2-n.y*scale;
    // 短屏放不下整组时优先展示开头；多支展开后若相距很远则保留父节点。
    if(scale<=vertical) ty=clamp(ty,pad-y1*scale,vh-pad-y2*scale);
    else if((n.y+n.h/2-y1)*scale<=vh-2*pad) ty=pad-y1*scale;
    else ty=vh/2-n.y*scale;
    if(width*scale<vw-2*edge) tx=(vw-width*scale)/2;
    if(!mobile() && height*scale<vh-2*pad) ty=(vh-height*scale)/2;
    paint();
  }
  function toggle(n) {
    // 收回一层时退回父分支，方便直接选择相邻标题。
    const focus=expanded.has(n) && n.parent ? n.parent : n;
    const x=tx+focus.x*scale, y=ty+focus.y*scale;
    if(expanded.has(n)) expanded.delete(n); else expanded.add(n);
    crumbs(focus); layout();
    if(focus===root && shown.length<=13) {
      fit(true,true);
      if(!inView(n)) {keepVisible(n); paint();}
    } else {
      reveal(focus,x,y);
      if(n!==focus && !within(n)) {keepVisible(n); paint();}
    }
  }
  function changeDepth(more) {
    const branches=shown.filter(n=>n.kids.length&&expanded.has(n)!==more);
    const depth=(more?Math.min:Math.max)(...branches.map(n=>n.level));
    const changing=branches.filter(n=>n.level===depth);
    // 逐层操作以正在阅读的分支为准。搜索到其他篇时不能跳回第一篇。
    let focus=selected;
    if(!inView(focus)) focus=nearest();
    if(focus.level<depth && focus!==found) {
      focus=changing.find(n=>n.key.startsWith(focus.key+"-"))||focus;
    }
    if(!more && changing.includes(focus.parent)) focus=focus.parent;
    const x=tx+focus.x*scale, y=ty+focus.y*scale;
    changing.forEach(n=>{
      if(more) expanded.add(n); else expanded.delete(n);
    });
    // 全局收起时移除更深的展开记忆，手动合上单个分支则保留。
    if(!more) for(const n of expanded) if(n.level>=depth) expanded.delete(n);
    crumbs(focus);
    layout();
    if(shown.length<=13 && fitScale()>=.72) fit();
    else if((changing.includes(focus)||focus.visible.length) && focus!==found) reveal(focus,x,y);
    else {tx=x-focus.x*scale;ty=y-focus.y*scale;keepVisible(focus);paint();}
  }
  function reset() {
    expanded.clear(); expanded.add(root);
    if(vw>=780 && vh>=495) expanded.add(root.kids[0]);
    search.value=""; find(); crumbs(root); layout(); fit(false,true);
  }
  get("more").onclick=()=>changeDepth(true);
  get("less").onclick=()=>changeDepth(false);
  get("fit").onclick=()=>fit();
  get("minus").onclick=()=>zoom(scale/1.25);
  get("plus").onclick=()=>zoom(scale*1.25);
  get("scale").onclick=()=>zoom(1);
  get("reset").onclick=reset;
  let matches=[], match=-1;
  const normal=s=>s.normalize("NFKC").toLowerCase().replace(/\s+/g,"")
    .replaceAll("−","-").replaceAll("≤","<=").replaceAll("≥",">=");
  function find() {
    const q=normal(search.value);
    if(found) found.element.classList.remove("found");
    found=null; match=-1;
    // 优先定位概念标题，仍能按原文标题或某条公式查找。
    matches=q ? all.filter(n=>normal((n.num||"")+n.label).includes(q) ||
      (n.alias&&normal((n.num||"")+n.alias).includes(q)))
      .sort((a,b)=>Number(!!a.fact)-Number(!!b.fact)) : [];
    get("hits").textContent=q ? (matches.length?matches.length+" 项":"未找到") : "";
    get("next").hidden=!matches.length;
  }
  function locate(step) {
    if(!matches.length) return;
    match=(match<0 && step<0?matches.length-1:(match+step+matches.length)%matches.length);
    found=matches[match];
    for(let n=found.parent;n;n=n.parent) expanded.add(n);
    layout(); center(found);
    get("hits").textContent=(match+1)+" / "+matches.length;
    if(mobile() || touch()) search.blur();
  }
  search.oninput=find;
  search.onkeydown=e=>{
    if(e.key==="Enter"&&!e.isComposing) {e.preventDefault();locate(e.shiftKey?-1:1);}
    if(e.key==="Escape") {search.value="";find();stage.focus();}
  };
  get("next").onclick=()=>locate(1);

  // 鼠标、触屏拖动共用一套坐标，两指以中点为缩放中心。
  const pointers=new Map();
  let dragged=false;
  function midpoint() {
    const [a,b=a]=pointers.values(), r=stage.getBoundingClientRect();
    return {x:(a.x+b.x)/2-r.left,y:(a.y+b.y)/2-r.top,d:Math.hypot(a.x-b.x,a.y-b.y)};
  }
  stage.addEventListener("pointerdown",e=>{
    if(e.button!==0 || pointers.size>=2) return;
    if(!pointers.size) dragged=false;
    pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    if(pointers.size===2) dragged=true;
  });
  stage.addEventListener("dragstart",e=>e.preventDefault());
  window.addEventListener("pointermove",e=>{
    const origin=pointers.get(e.pointerId);
    if(!origin) return;
    if(!dragged&&Math.hypot(origin.x-e.clientX,origin.y-e.clientY)<5) return;
    dragged=true; stage.classList.add("dragging");
    if(!stage.hasPointerCapture(e.pointerId)) stage.setPointerCapture(e.pointerId);
    const prev=midpoint();
    pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    const now=midpoint();
    tx+=now.x-prev.x; ty+=now.y-prev.y;
    zoom(prev.d>0 ? scale*now.d/prev.d : scale,now.x,now.y,false);
  });
  const stop=e=>{
    if(!pointers.delete(e.pointerId)) return;
    if(!pointers.size) {
      stage.classList.remove("dragging");
      if(dragged) paint();
    }
  };
  window.addEventListener("pointerup",stop);
  window.addEventListener("pointercancel",stop);
  window.addEventListener("blur",()=>{pointers.clear();stage.classList.remove("dragging");});
  stage.addEventListener("click",e=>{
    if(dragged && e.detail) {e.preventDefault();e.stopPropagation();}
  },true);
  stage.addEventListener("wheel",e=>{
    e.preventDefault();
    const r=stage.getBoundingClientRect(), unit=e.deltaMode===1?16:1;
    if(e.ctrlKey||e.metaKey) zoom(scale*Math.exp(-e.deltaY*.01),e.clientX-r.left,e.clientY-r.top,false);
    else {
      tx-=(e.deltaX+(e.shiftKey?e.deltaY:0))*unit;
      if(!e.shiftKey) ty-=e.deltaY*unit;
      paint(false);
    }
  },{passive:false});

  function show() {
    if(!document.documentElement.classList.contains("map-open")) {
      if(dialog.open) dialog.close();
      return;
    }
    if(!initialized) {
      vw=stage.clientWidth; vh=stage.clientHeight;
      initialized=true; reset();
    } else if(vw!==stage.clientWidth||vh!==stage.clientHeight) {
      const focus=inView(selected) ? selected : nearest();
      const oldWidth=vw, oldHeight=vh;
      const x=(tx+(focus.x+focus.w/2)*scale)/vw, y=(ty+focus.y*scale)/vh;
      layout();
      if(automatic && selected===root && shown.length<=13) return fit(false,true);
      if(oldWidth===vw && (oldHeight<330)===(vh<330)) {
        // 地址栏或键盘改变可用高度时保留横向位置。
        ty+=(vh-oldHeight)/2;
      } else {
        scale=Math.min(scale,(vw-20)/focus.w);
        tx=x*vw-(focus.x+focus.w/2)*scale; ty=y*vh-focus.y*scale;
      }
      keepVisible(focus); paint(false);
    }
  }
  // 同一阅读页内返回导图时，保留展开状态、搜索结果与视口。无需写学习存档。
  window.addEventListener("hashchange",show);
  new ResizeObserver(show).observe(stage);
  show();
})();
