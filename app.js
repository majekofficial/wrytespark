(function(){
"use strict";
function $(sel,root){return (root||document).querySelector(sel);}
function $$(sel,root){return Array.prototype.slice.call((root||document).querySelectorAll(sel));}

/* Preview only: images embedded once in window.__WS_IMGS, assigned here */
if(window.__WS_IMGS){$$("img[data-img]").forEach(function(im){
  var d=window.__WS_IMGS[im.getAttribute("data-img")];if(d)im.src=d;});}

/* Mobile menu */
var menuBtn=$("#menu-btn"),nav=$("#main-nav");
if(menuBtn&&nav){menuBtn.addEventListener("click",function(){
  var open=nav.classList.toggle("open");menuBtn.setAttribute("aria-expanded",open?"true":"false");
});}
function closeMenu(){if(nav)nav.classList.remove("open");if(menuBtn)menuBtn.setAttribute("aria-expanded","false");}

/* Preview hash routing (only active when .page sections exist) */
var pages=$$(".page[data-route]");
function route(){
  if(!pages.length)return;
  var hash=location.hash.replace(/^#\/?/,"")||"home";
  var target=null;
  pages.forEach(function(p){if(p.getAttribute("data-route")===hash)target=p;});
  if(!target)target=pages[0];
  pages.forEach(function(p){p.classList.toggle("active",p===target);});
  $$("#main-nav a[data-route]").forEach(function(a){
    if(a.getAttribute("data-route")===target.getAttribute("data-route"))a.setAttribute("aria-current","page");
    else a.removeAttribute("aria-current");
  });
  document.title=target.getAttribute("data-title")||document.title;
  closeMenu();
  var scrollId=sessionStorage.getItem("ws_scrollto");
  sessionStorage.removeItem("ws_scrollto");
  if(scrollId){var el=document.getElementById(scrollId);if(el&&el.scrollIntoView){el.scrollIntoView();return;}}
  window.scrollTo(0,0);
}
window.addEventListener("hashchange",route);
$$("[data-scrollto]").forEach(function(a){a.addEventListener("click",function(){
  sessionStorage.setItem("ws_scrollto",a.getAttribute("data-scrollto"));
  if(pages.length&&location.hash===a.getAttribute("href"))route();
});});

/* Program preselect from "Register your interest" buttons */
$$("[data-preselect]").forEach(function(a){a.addEventListener("click",function(){
  sessionStorage.setItem("ws_preselect",a.getAttribute("data-preselect"));applyPreselect();
});});

/* FAQ accordion: one open at a time */
$$("details.faq").forEach(function(d){d.addEventListener("toggle",function(){
  if(d.open)$$("details.faq").forEach(function(o){if(o!==d)o.open=false;});
});});

/* Blog search + filter */
var blogSearch=$("#blog-search"),activeFilter="All";
function applyBlogFilter(){
  var q=blogSearch?blogSearch.value.trim().toLowerCase():"";
  var visible=0;
  $$("#blog-grid .blog-card,.featured-card").forEach(function(card){
    var okCat=activeFilter==="All"||card.getAttribute("data-category")===activeFilter;
    var okQ=!q||(card.getAttribute("data-search")||"").indexOf(q)>-1;
    var show=okCat&&okQ;card.style.display=show?"":"none";if(show)visible++;
  });
  var none=$("#blog-none");if(none)none.style.display=visible?"none":"block";
}
if(blogSearch)blogSearch.addEventListener("input",applyBlogFilter);
$$(".filter-btn").forEach(function(b){b.addEventListener("click",function(){
  activeFilter=b.getAttribute("data-filter");
  $$(".filter-btn").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
  applyBlogFilter();
});});

/* Form helpers */
function setInvalid(field,bad){
  var wrap=field.closest(".field");if(wrap)wrap.classList.toggle("invalid",bad);
  field.setAttribute("aria-invalid",bad?"true":"false");return !bad;
}
function validEmail(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);}
function validateField(field){
  var v=(field.value||"").trim();
  if(field.type==="checkbox")return setInvalid(field,field.required&&!field.checked);
  if(field.required&&!v)return setInvalid(field,true);
  if(field.type==="email"&&v&&!validEmail(v))return setInvalid(field,true);
  if(field.type==="tel"&&v&&v.replace(/\D/g,"").length<7)return setInvalid(field,true);
  return setInvalid(field,false);
}
function validateForm(form){
  var ok=true,first=null;
  $$("input,select,textarea",form).forEach(function(f){
    if(f.name==="bot-field"||f.type==="hidden")return;
    if(!validateField(f)){ok=false;if(!first)first=f;}
  });
  if(first)first.focus();
  return ok;
}
$$("form[data-validate]").forEach(function(form){
  $$("input,select,textarea",form).forEach(function(f){
    f.addEventListener("blur",function(){validateField(f);});
    f.addEventListener("input",function(){if(f.closest(".field")&&f.closest(".field").classList.contains("invalid"))validateField(f);});
  });
});

/* Netlify Forms submission (main link: wrytespark.netlify.app).
   On GitHub Pages / local preview the POST cannot succeed, so we show
   the brand email instead of pretending it sent. */
function submitNetlify(form,successId,errorId){
  var success=$(successId),error=$(errorId);
  var submit=form.querySelector('button[type="submit"]');
  var original=submit?submit.textContent:"";
  if(success)success.style.display="none";
  if(error)error.style.display="none";
  if(submit){submit.disabled=true;submit.textContent="Sending…";}
  var body=new URLSearchParams(new FormData(form)).toString();
  fetch("/",{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:body})
    .then(function(res){
      if(!res.ok)throw new Error("submit failed");
      form.reset();
      if(success){success.style.display="block";success.scrollIntoView&&success.scrollIntoView({block:"center"});}
    })
    .catch(function(){
      if(error){error.style.display="block";error.scrollIntoView&&error.scrollIntoView({block:"center"});}
    })
    .then(function(){if(submit){submit.disabled=false;submit.textContent=original;}});
}

/* Registration */
var regForm=$("#register-form");
function applyPreselect(){
  var sel=$("#reg-program");if(!sel)return;
  var want=sessionStorage.getItem("ws_preselect");if(!want)return;
  for(var i=0;i<sel.options.length;i++){if(sel.options[i].value===want){sel.selectedIndex=i;return;}}
  var opt=document.createElement("option");opt.value=want;opt.textContent=want;sel.appendChild(opt);sel.value=want;
}
if(regForm){
  applyPreselect();
  var typeRadios=$$('input[name="program-type"]',regForm);
  function syncPaidNote(){
    var checked=$('input[name="program-type"]:checked',regForm);
    var note=$("#paid-note");
    if(note)note.style.display=(checked&&checked.value==="Paid program")?"block":"none";
  }
  typeRadios.forEach(function(r){r.addEventListener("change",syncPaidNote);});syncPaidNote();
  regForm.addEventListener("submit",function(e){
    e.preventDefault();
    if(!validateForm(regForm))return;
    submitNetlify(regForm,"#register-success","#register-error");
    setTimeout(syncPaidNote,50);
  });
}

/* Contact */
var contactForm=$("#contact-form");
if(contactForm){contactForm.addEventListener("submit",function(e){
  e.preventDefault();if(!validateForm(contactForm))return;
  submitNetlify(contactForm,"#contact-success","#contact-error");
});}

applyBlogFilter();route();
})();
