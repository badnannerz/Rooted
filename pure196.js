// Pure 3v3 tier calibration: neutral secondary affinities remain unchanged.
function p196PurpleScale(u,n){return n===3&&u.co===4?([1,.875,.935,1.035][u.lv]??1):1;}
const p196DamageBefore=f97DamageBase148;
f97DamageBase148=function(u,v,raw,kind,q=0){const scale=v.f148Team?.length===3&&(kind==='direct'||kind==='splash')?p196PurpleScale(u,u.f148Team?.length):1;return p196DamageBefore(u,v,raw*scale,kind,q);};
function p196Guide(){return f171Card('Pure 3 vs 3 · secondary parity','<p>Green, Orange and Purple retain neutral mutual affinity. Purple direct and splash damage (including flat strike bonuses) are scaled only when both opening armies have three recruits. Retaliation is unchanged. Other army sizes retain their native values. The three-recruit power estimate assumes a three-recruit opponent.</p>'+f171Table(['Evolution','Purple damage multiplier'],[1,2,3].map(l=>[F171_TIERS[l],f171Pct(p196PurpleScale({co:4,lv:l},3))]))+'<p>These adjustments target approximately equal secondary-color win rates, not a guaranteed result in every formation.</p>');}
const p196ColorsBefore=f171Colors;f171Colors=()=>p196ColorsBefore()+p196Guide();
const p196ColorBefore=f171Color;f171Color=c=>p196ColorBefore(c)+(c===4?p196Guide():'');
