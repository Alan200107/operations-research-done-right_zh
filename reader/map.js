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
    const {label,num,target}=data;
    const n={label,num,target,key,parent,level};
    all.push(n);
    n.kids=(data.children||[]).map((child,i)=>tree(child,key+"-"+i,n,level+1));
    return n;
  }
  const root=tree(JSON.parse(get("data").textContent));
  let shown=[], selected=root, found=null, width=0, height=0, vw=0, vh=0;
  let scale=1, tx=0, ty=0, initialized=false, automatic=true;
  const mobile=()=>stage.clientWidth<=680;
  const clamp=(x,a,b)=>Math.max(a,Math.min(x,b));

  function create(n) {
    const node=n.element=el("div","map-node"), face=el("div","map-face");
    node.dataset.key=n.key; node.dataset.level=n.level;
    node.append(face);
    const branch=n.kids.length>0;
    const title=branch ? el("button","map-toggle") : el("span","map-label");
    if(n.num) title.append(el("span","map-num",n.num));
    title.append(el("span","",n.label));
    face.append(title);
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
      face.append(a); n.link=a;
    }
    if(n.parent) {
      n.path=document.createElementNS(svgNS,"path");
      n.path.setAttribute("stroke",["","#a8b4ff","#aac1e4","#8fceb5","#e2bb94"][n.level]);
      n.path.setAttribute("stroke-width","1.6");
    }
    node.onkeydown=e=>{
      if(e.altKey||e.metaKey||e.ctrlKey) return;
      const i=shown.indexOf(n);
      let next;
      switch(e.key) {
        case "ArrowRight":
          if(n.kids.length && !expanded.has(n)) toggle(n);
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
      if(next) (next.button||next.link).focus({preventScroll:true});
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
        bottom[i]+(n.level+i===0 ? 19 : 14)-y));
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
      columns[n.level]=Math.max(columns[n.level]||0,n.w);
    }
    const gap=mobile()?32:76, x=[0];
    columns.forEach((w,i)=>x.push(x[i]+w+gap));
    width=x.at(-1)-gap;
    const {top,bottom}=arrange(root);
    const min=Math.min(...top);
    height=Math.max(...bottom)-min;
    for(const n of shown) {
      const p=n.parent;
      n.x=x[n.level]; n.y=p ? p.y+n.offset : -min;
      n.element.style.transform=`translate(${n.x}px,${n.y-n.h/2}px)`;
      if(!p) continue;
      const start=p.x+p.w, half=(n.x-start)*.48;
      n.path.setAttribute("d",`M${start} ${p.y} C${start+half} ${p.y},${n.x-half} ${n.y},${n.x} ${n.y}`);
    }
    get("more").disabled=!shown.some(n=>n.kids.length&&!expanded.has(n));
    get("less").disabled=!expanded.has(root);
  }

  const within=n=>tx+n.x*scale>=5 && tx+(n.x+n.w)*scale<=vw-5 &&
    ty+(n.y-n.h/2)*scale>=5 && ty+(n.y+n.h/2)*scale<=vh-5;
  function paint(smooth=true) {
    // 保留部分画面，防止拖动过头后找不到导图。
    const mx=Math.min(55,width*scale/2), my=Math.min(50,height*scale/2);
    tx=clamp(tx,mx-width*scale,vw-mx);
    ty=clamp(ty,my-height*scale,vh-my);
    world.classList.toggle("smooth",smooth);
    world.style.transform=`translate(${tx}px,${ty}px) scale(${scale})`;
    get("scale").textContent=Math.round(scale*100)+"%";
    get("plus").disabled=scale>=2.5; get("minus").disabled=scale<=.012;
  }
  function zoom(next,x=vw/2,y=vh/2,smooth=true) {
    automatic=false;
    next=clamp(next,.012,2.5);
    tx=x-(x-tx)*next/scale; ty=y-(y-ty)*next/scale;
    scale=next; paint(smooth);
  }
  function fitScale() {
    const pad=mobile()?22:76;
    return clamp(Math.min((vw-pad)/width,(vh-36)/height),.012,1);
  }
  function fit(smooth=true) {
    automatic=true;
    scale=fitScale();
    tx=(vw-width*scale)/2; ty=(vh-height*scale)/2;
    paint(smooth);
  }
  function crumbs(n) {
    selected=n;
    trail.replaceChildren();
    const items=[];
    for(let item=n;item;item=item.parent) items.unshift(item);
    for(const item of items) {
      const b=el("button");
      b.append(el("span","",item.label));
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
    scale=Math.min(Math.max(1,scale),(vw-26)/n.w);
    tx=vw/2-(n.x+n.w/2)*scale; ty=vh/2-n.y*scale;
    paint();
  }
  // 点击展开后尽量保留原位置，窄屏优先把下一列放进视口。
  function reveal(n,wasX,wasY) {
    if(automatic && fitScale()>=.82) return fit();
    const group=n.visible.length?n.visible:[n];
    const a=group[0], b=group.at(-1);
    const wide=Math.max(...group.map(c=>c.w));
    const edge=mobile()?12:26;
    const both=(vw-2*edge)/(a.x+wide-n.x);
    if(automatic && mobile()) scale=both>=.82 ? Math.min(1,both) : 1;
    scale=Math.min(Math.max(.82,scale),(vw-2*edge)/wide);
    tx=wasX-n.x*scale; ty=wasY-n.y*scale;
    const right=a.x+wide;
    const left=(right-n.x)*scale<=vw-2*edge?n.x:a.x;
    tx=clamp(tx,edge-left*scale,vw-edge-right*scale);
    const y1=a.y-a.h/2, y2=b.y+b.h/2;
    ty=(y2-y1)*scale<=vh-2*edge ?
      clamp(ty,edge-y1*scale,vh-edge-y2*scale) : vh/2-n.y*scale;
    if(width*scale<vw-2*edge) tx=(vw-width*scale)/2;
    if(mobile() && width*scale>vw && n!==root) ty=vh/2-n.y*scale;
    else if(height*scale<vh-2*edge) ty=(vh-height*scale)/2;
    paint();
  }
  function toggle(n) {
    const x=tx+n.x*scale, y=ty+n.y*scale;
    if(expanded.has(n)) expanded.delete(n); else expanded.add(n);
    crumbs(n); layout();
    if(n===root && shown.length<=13) fit();
    else reveal(n,x,y);
  }
  function changeDepth(more) {
    const branches=shown.filter(n=>n.kids.length&&expanded.has(n)!==more);
    const depth=(more?Math.min:Math.max)(...branches.map(n=>n.level));
    branches.filter(n=>n.level===depth).forEach(n=>{
      if(more) expanded.add(n); else expanded.delete(n);
    });
    // 全局收起时移除更深的展开记忆，手动合上单个分支则保留。
    if(!more) for(const n of expanded) if(n.level>=depth) expanded.delete(n);
    while(selected.parent&&!expanded.has(selected.parent)) selected=selected.parent;
    layout();
    if(!shown.includes(selected)) selected=root;
    crumbs(selected);
    if(shown.length<=13) fit();
    else {
      const focus=shown.find(n=>n.level===depth&&n.kids.length&&n.key.startsWith(selected.key))||
        shown.find(n=>n.level===depth&&n.kids.length)||root;
      reveal(focus,tx+focus.x*scale,ty+focus.y*scale);
    }
  }
  function reset() {
    expanded.clear(); expanded.add(root);
    if(vw>=780 && vh>=495) expanded.add(root.kids[0]);
    search.value=""; find(); crumbs(root); layout(); fit(false);
  }
  get("more").onclick=()=>changeDepth(true);
  get("less").onclick=()=>changeDepth(false);
  get("fit").onclick=()=>fit();
  get("minus").onclick=()=>zoom(scale/1.25);
  get("plus").onclick=()=>zoom(scale*1.25);
  get("scale").onclick=()=>zoom(1);
  get("reset").onclick=reset;
let matches=[], match=-1;
  const normal=s=>s.normalize("NFKC").toLowerCase().replace(/\s+/g,"");
  function find() {
    const q=normal(search.value);
    if(found) found.element.classList.remove("found");
    found=null; match=-1;
    matches=q ? all.filter(n=>normal((n.num||"")+n.label).includes(q)) : [];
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
    if(mobile()) search.blur();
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
    pointers.delete(e.pointerId);
    if(!pointers.size) stage.classList.remove("dragging");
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
    if(!document.documentElement.classList.contains("map-open")) return;
    if(!initialized) {
      vw=stage.clientWidth; vh=stage.clientHeight;
      initialized=true; reset();
    } else if(vw!==stage.clientWidth||vh!==stage.clientHeight) {
      layout();
      if(automatic && ((selected===root && shown.length<=13) || fitScale()>=.82)) fit(false);
      else center(selected);
    }
  }
  // 同一阅读页内返回导图时，保留展开状态、搜索结果与视口。无需写学习存档。
  window.addEventListener("hashchange",show);
  new ResizeObserver(show).observe(stage);
  show();
})();
