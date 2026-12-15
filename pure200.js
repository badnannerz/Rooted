const p198ColorsBefore=f171Colors;f171Colors=()=>p198ColorsBefore()+f171Card('Pure threes · mixed colors','<p>Chromatic Alliance is disabled when exactly three recruits are deployed. Menagerie, tribes, shape bonuses and Twilight Covenant remain available. Four or more deployed recruits retain their existing Chromatic rules.</p>');
// Experimental Spectral support tuning, Pure three-recruit armies only.
function p199BoostScale(u,n){return u.co===11&&n===3?.75:1;}
const p199LinkBefore=f104Links;
f104Links=function(b){const links=p199LinkBefore(b);if(b.length===3)for(const l of links)if(l.m.co===11)l.rate*=.85;return links;};
const p199BoostBefore=f122Boost;
f122Boost=function(u){return p199BoostBefore(u)*p199BoostScale(u,u.f148Team?.length);};
const p199ColorBefore=f171Color;
f171Color=function(c){return p199ColorBefore(c)+(c===11?f171Card('Pure threes · experimental Spectral tuning','<p>Three-recruit Spectral Menagerie and Prismatic link strength is 85% of its normal rate. Adjacent attack and armor buffs are 75% of their normal value. Healing, revival and targeting protection are unchanged. Larger armies use the original values.</p>'+f171Table(['Evolution','Menagerie sharing'],[1,2,3].map(l=>[F171_TIERS[l],f171Pct(.85*f110Role({co:11,lv:l}).link)]))):'');};

// Experimental Pure economy and three-recruit Rainbow link calibration.
function p200Prism(lv){return [0,1,2.5,5][lv]||1;}
const p200EconomyBefore=f171Economy;
f171Economy=()=>p200EconomyBefore()+f171Card('Pure round gold caps',f171Table(['Shop tier','Maximum round income'],[1,2,3,4,5,6].map(t=>[t,P200_INCOME_CAP[t]+'g']))+'<p>Base round income grows from 3g by 1g per round, up to 10g. The existing loss bonus and Tier 6 +2g are included in the tier cap. Selling recruits can add gold during recruitment. Upgrading changes the cap beginning next round. Classic is unchanged.</p>');
const p200RainbowBefore=f171Color;
f171Color=c=>p200RainbowBefore(c)+(c===10?f171Card('Pure threes · Rainbow Prismatic Link',f171Table(['Evolution','Prismatic package'],[1,2,3].map(l=>[F171_TIERS[l],p200Prism(l)+'×']))+'<p>Only the shared Prismatic package changes in three-recruit formations. Native Rainbow healing, resurrection, wildcard formations and fusion are unchanged. Larger armies retain 1× / 3× / 9× scaling.</p>'):'');

