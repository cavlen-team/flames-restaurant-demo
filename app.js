(function(){
"use strict";
var reduce = matchMedia("(prefers-reduced-motion:reduce)").matches || /[?&]qa=1/.test(location.search);

/* ---------- sticky panel: the photo follows the dish you read ---------- */
var A = document.getElementById("pimgA"), B = document.getElementById("pimgB");
var showingA = true, cur = "a/d9.webp";
function swap(src){
  if(!src || src === cur) return;
  cur = src;
  var inEl = showingA ? B : A, outEl = showingA ? A : B;
  inEl.src = src;
  inEl.onload = function(){
    inEl.classList.add("show"); outEl.classList.remove("show"); showingA = !showingA;
  };
  if(inEl.complete && inEl.naturalWidth){ inEl.classList.add("show"); outEl.classList.remove("show"); showingA = !showingA; }
}
var spy = new IntersectionObserver(function(es){
  es.forEach(function(e){
    if(!e.isIntersecting) return;
    document.querySelectorAll(".dish.on").forEach(function(d){ d.classList.remove("on"); });
    if(e.target.classList.contains("dish")) e.target.classList.add("on");
    swap(e.target.getAttribute("data-img"));
  });
},{ rootMargin:"-42% 0px -50% 0px", threshold:0 });
document.querySelectorAll("[data-img]").forEach(function(el){ spy.observe(el); });

/* ---------- mobile: tap a dish to see its photo ---------- */
document.querySelectorAll(".dish").forEach(function(d){
  d.addEventListener("click", function(ev){
    if(ev.target.closest(".add")) return;
    if(!d.querySelector(".dp img")) return;
    d.classList.toggle("open");
  });
  d.addEventListener("keydown", function(ev){
    if(ev.key !== "Enter" && ev.key !== " ") return;
    if(ev.target.closest(".add")) return;
    if(!d.querySelector(".dp img")) return;
    ev.preventDefault(); d.classList.toggle("open");
  });
});

/* ---------- order tray ---------- */
var picks = new Map();
var tray = document.getElementById("tray"), tcount = document.getElementById("tcount"),
    titems = document.getElementById("titems"), ttotal = document.getElementById("ttotal");
function money(n){ return n.toLocaleString("en-US"); }
function render(){
  var count = 0, total = 0, chips = [];
  picks.forEach(function(q, name){ count += q.n; total += q.n * q.p; chips.push(name + (q.n > 1 ? " ×" + q.n : "")); });
  tray.classList.toggle("up", count > 0);
  tcount.textContent = count ? ("طلبك (" + count + ")") : "طلبك";
  titems.innerHTML = "";
  chips.forEach(function(c){ var s = document.createElement("span"); s.textContent = c; titems.appendChild(s); });
  ttotal.innerHTML = count ? (money(total) + ' ج<small>قبل 14% ضريبة</small>') : "";
  document.querySelectorAll(".add").forEach(function(b){
    var q = picks.get(b.getAttribute("data-name"));
    b.classList.toggle("in", !!q);
    b.textContent = q ? q.n : "+";
  });
}
document.querySelectorAll(".add").forEach(function(b){
  b.addEventListener("click", function(ev){
    ev.stopPropagation();
    var name = b.getAttribute("data-name"), p = +b.getAttribute("data-price");
    var q = picks.get(name) || { n:0, p:p };
    q.n++; picks.set(name, q);
    render();
    if(!reduce && window.gsap) gsap.fromTo(b, {scale:1.5}, {scale:1, duration:.35, ease:"back.out(3)"});
  });
});
document.getElementById("tclear").addEventListener("click", function(){ picks.clear(); render(); });

/* ---------- counters ---------- */
document.querySelectorAll(".stats b[data-n]").forEach(function(el){
  var target = parseFloat(el.getAttribute("data-n")), dec = +(el.getAttribute("data-d") || 0);
  if(reduce || !window.gsap || !window.ScrollTrigger) return;
  var obj = { v:0 };
  gsap.to(obj, { v:target, duration:1.4, ease:"power2.out",
    scrollTrigger:{ trigger:el, start:"top 88%", once:true },
    onUpdate:function(){ el.textContent = dec ? obj.v.toFixed(dec) : Math.round(obj.v).toLocaleString("en-US"); } });
});

/* ---------- entrances + the receipt printing ---------- */
if(!reduce && window.gsap && window.ScrollTrigger){
  gsap.registerPlugin(ScrollTrigger);
  gsap.from(".ask h1, .ask p, .ask .facts", { y:26, opacity:0, duration:.8, stagger:.1, ease:"power3.out" });
  document.querySelectorAll(".cat").forEach(function(c){
    gsap.from(c, { y:30, opacity:0, duration:.7, ease:"power3.out",
      scrollTrigger:{ trigger:c, start:"top 88%", once:true } });
  });
  gsap.from(".wall figure", { y:34, opacity:0, duration:.7, stagger:.08, ease:"power3.out",
    scrollTrigger:{ trigger:".wall", start:"top 85%", once:true } });
  gsap.from(".note", { y:24, opacity:0, duration:.7, stagger:.12, ease:"power3.out",
    scrollTrigger:{ trigger:".notes", start:"top 80%", once:true } });
  /* the signature: the receipt prints out of the till */
  gsap.fromTo("#receipt",
    { clipPath:"inset(0 0 100% 0)", y:-24 },
    { clipPath:"inset(0 0 0% 0)", y:0, duration:1.5, ease:"power2.inOut",
      scrollTrigger:{ trigger:".till", start:"top 62%", once:true } });
  gsap.from(".wcap .in", { y:26, opacity:0, duration:.8, ease:"power3.out",
    scrollTrigger:{ trigger:".window", start:"top 70%", once:true } });
}
})();
