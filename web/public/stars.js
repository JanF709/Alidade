(function(){var s=document.getElementById('sky');if(!s)return;var R=Math.random,n=Math.min(400,Math.round(innerWidth*innerHeight/6000));
for(var i=0;i<n;i++){var e=document.createElement('i'),b=R()<.08,z=b?2:(R()<.5?1:1.5);
e.className='st'+(b?' b':'');e.style.cssText='left:'+(R()*100)+'%;top:'+(R()*100)+'%;width:'+z+'px;height:'+z+'px;--o:'+(.3+R()*.6).toFixed(2)+';--d:'+(3+R()*4).toFixed(1)+'s;--w:-'+(R()*7).toFixed(1)+'s';s.appendChild(e);}
if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function shoot(){if(!document.hidden){var m=document.createElement('i'),r=R()<.5;m.className='meteor';
m.style.cssText='left:'+(r?10+R()*45:45+R()*45)+'%;top:'+(5+R()*40)+'%;--a:'+(r?18+R()*20:142+R()*20).toFixed(0)+'deg;--l:'+(260+R()*260).toFixed(0)+'px;--t:'+(.8+R()*.6).toFixed(2)+'s';
m.addEventListener('animationend',function(){m.remove()});s.appendChild(m);}
setTimeout(shoot,6000+R()*10000);}
setTimeout(shoot,2500+R()*3500);})();
