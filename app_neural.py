import React, { useEffect, useMemo, useRef, useState } from "react";
import { Activity, AlertTriangle, Camera, CheckCircle2, Droplets, Eye, Fan, Flame, Gauge, Lightbulb, Maximize2, RefreshCw, Volume2, Wifi, X, Zap } from "lucide-react";

type Boiler = "Hijau" | "Kuning 1" | "Kuning 2" | "Kuning 3" | "Merah";
type ValveMode = "OTOMATIS" | "MANUAL" | "HYBRID" | "REMOTE";
type Valve = { name:string; code:string; open:boolean; mode:ValveMode; flow:string };
type Tool = { id:number; name:string; detail:string; value:string; light:string; active:boolean };

const boilerInfo: Record<Boiler, {label:string; desc:string; color:string}> = {
  "Hijau": {label:"Aman", desc:"Tekanan stabil.", color:"#2fe36a"},
  "Kuning 1": {label:"Warn Ringan", desc:"Suhu naik. Pantau.", color:"#ffcf24"},
  "Kuning 2": {label:"Warn Sedang", desc:"Siaga. Kurangi beban.", color:"#ffb020"},
  "Kuning 3": {label:"Diabaikan", desc:"Perlu cek manual.", color:"#ff8a1d"},
  "Merah": {label:"Emergency", desc:"Hentikan. Evakuasi area.", color:"#ff3b30"},
};
const boilerOrder: Boiler[] = ["Hijau","Kuning 1","Kuning 2","Kuning 3","Merah"];
const cameras = [
  {id:1,name:"KAMERA 1",place:"Ketel Uap Depan",icon:"🔥"},
  {id:2,name:"KAMERA 2",place:"Turbin Kiri",icon:"⚙"},
  {id:3,name:"KAMERA 3",place:"Turbin Kanan",icon:"⚙"},
  {id:4,name:"KAMERA 4",place:"Pipa Atas",icon:"〰"},
  {id:5,name:"KAMERA 5",place:"Pipa Bawah / Jambangan",icon:"💧"},
];
const angles = ["Depan","Atas","Samping Kiri","Samping Kanan"];
const initialValves: Valve[] = [
  {name:"Kran Utama Ketel",code:"KR-01",open:true,mode:"OTOMATIS",flow:"82%"},
  {name:"Kran Pipa Uap",code:"KR-02",open:true,mode:"HYBRID",flow:"74%"},
  {name:"Kran Air Dingin",code:"KR-03",open:false,mode:"MANUAL",flow:"0%"},
  {name:"Kran Buang ke Jambangan",code:"KR-04",open:false,mode:"REMOTE",flow:"0%"},
];
const initialTools: Tool[] = [
  {id:1,name:"Ketel Uap",detail:"Suhu & tekanan utama.",value:"312°C",light:"#2fe36a",active:true},
  {id:2,name:"Pipa + Stop Kran",detail:"Aliran uap terkontrol.",value:"4 KRAN",light:"#2fe36a",active:true},
  {id:3,name:"Glassmeter",detail:"Volume terukur infrared.",value:"150 / 250 L",light:"#ffcf24",active:true},
  {id:4,name:"Turbin Turbo",detail:"Putaran stabil.",value:"2.800 RPM",light:"#2fe36a",active:true},
  {id:5,name:"Alternator + DC",detail:"Output energi aktif.",value:"2.600 W",light:"#2fe36a",active:true},
  {id:6,name:"PLN",detail:"Jalur utama aktif.",value:"220 V",light:"#2fe36a",active:true},
  {id:7,name:"Pompa + IPAL",detail:"Air dingin & buang.",value:"3 POMPA",light:"#ffcf24",active:false},
  {id:8,name:"Mikro Kontroler ESP32S3",detail:"Otak kontrol pusat.",value:"WiFi ON",light:"#2fe36a",active:true},
];

function nowTime(){ const d=new Date(); return `${String(d.getHours()).padStart(2,"0")}:${String(d.getMinutes()).padStart(2,"0")}:${String(d.getSeconds()).padStart(2,"0")}`; }
function Lamp({color,active=true,size=18}:{color:string;active?:boolean;size?:number}){ return <span aria-hidden style={{width:size,height:size,borderRadius:"50%",background:active?color:"#35403a",boxShadow:active?`0 0 14px ${color}`:"none",border:"2px solid #07100a",display:"inline-block",flexShrink:0}}/>; }
function Btn({children,onClick,variant="dark",className=""}:{children:React.ReactNode;onClick?:()=>void;variant?:string;className?:string}){
  const styles = variant==="cyan" ? "bg-[#35d7ff] text-black border-[#9befff]" : variant==="yellow" ? "bg-[#ffcf24] text-black border-[#ffe77a]" : variant==="red" ? "bg-[#ff3b30] text-white border-[#ff8a80]" : variant==="green" ? "bg-[#2fe36a] text-black border-[#8fffb3]" : "bg-[#1d2620] text-white border-[#46534a]";
  return <button onClick={onClick} className={`${styles} min-h-[44px] px-3 py-2 border-2 rounded-sm font-bold tracking-wide text-[15px] sm:text-base active:translate-y-[1px] ${className}`}>{children}</button>;
}
function Box({title,icon,children,accent="#35d7ff",className=""}:{title:string;icon?:React.ReactNode;children:React.ReactNode;accent?:string;className?:string}){
  return <section className={`bg-[var(--surface)] border-2 border-[var(--line)] rounded-sm overflow-hidden ${className}`}>
    <div className="flex items-center justify-between gap-2 px-3 py-2 border-b-2 border-[var(--line)] bg-[#171e19]">
      <h2 className="flex items-center gap-2 text-base sm:text-lg font-bold tracking-wide leading-tight">{icon}{title}</h2>
      <span className="w-2.5 h-2.5 rounded-full" style={{background:accent,boxShadow:`0 0 10px ${accent}`}} />
    </div>
    <div className="p-3 sm:p-4">{children}</div>
  </section>;
}
function MiniCam({cam,active,onView,compact=false}:{cam:typeof cameras[number];active?:boolean;onView:()=>void;compact?:boolean}){
  return <article className={`border-2 rounded-sm overflow-hidden bg-[#0e140f] ${active?"border-[#35d7ff]":"border-[var(--line)]"}`}>
    <div className="relative h-[118px] sm:h-[132px] bg-[radial-gradient(circle_at_30%_30%,#34463a_0,#10170f_52%,#050806_100%)] overflow-hidden">
      <div className="absolute inset-0 opacity-30" style={{backgroundImage:"linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px)",backgroundSize:"18px 18px"}} />
      <div className="absolute left-4 top-8 w-24 h-10 border-[5px] border-[#78897e] rounded-full rotate-[-12deg] opacity-80" />
      <div className="absolute right-3 top-12 w-16 h-16 border-2 border-[#ffcf24] rounded-full flex items-center justify-center"><span className="text-2xl">{cam.icon}</span></div>
      <div className="absolute bottom-2 left-2 right-2 h-1 bg-[#34463a]"><div className="h-full bg-[#35d7ff]" style={{width:"68%"}} /></div>
      <div className="absolute left-2 top-2 h-[2px] w-14 bg-red-500 scan-line" />
      <div className="absolute top-2 left-2 flex items-center gap-1 bg-black/70 px-1.5 py-0.5"><span className="w-2 h-2 rounded-full bg-red-500 live-dot" /><span className="mono text-[11px] font-bold text-white">LIVE</span></div>
      <span className="absolute top-2 right-2 mono text-[10px] bg-black/70 px-1.5 py-0.5">CAM {cam.id}</span>
    </div>
    <div className="p-2.5">
      <p className="font-bold leading-tight">{cam.name} - {cam.place}</p>
      {!compact && <p className="text-sm text-[#9dada2] leading-tight">Semua sisi teramati.</p>}
      <Btn onClick={onView} className="w-full mt-2 !min-h-[40px]"><span className="flex items-center justify-center gap-2"><Eye size={17}/> LIHAT</span></Btn>
    </div>
  </article>;
}

export default function App(){
  const [tab,setTab]=useState(1);
  const [clock,setClock]=useState(nowTime());
  const [boiler,setBoiler]=useState<Boiler>("Hijau");
  const [angleIdx,setAngleIdx]=useState(0);
  const [mainCam,setMainCam]=useState(1);
  const [fullscreen,setFullscreen]=useState(false);
  const [temp,setTemp]=useState(312);
  const [pressure,setPressure]=useState(8.4);
  const [tempHistory,setTempHistory]=useState<number[]>([302,308,305,312,309,315,311,313]);
  const [valves,setValves]=useState<Valve[]>(initialValves);
  const [volume,setVolume]=useState(150);
  const [rpm,setRpm]=useState(2800);
  const [pwm,setPwm]=useState(72);
  const [turbineOn,setTurbineOn]=useState(true);
  const [watt,setWatt]=useState(2600);
  const [power,setPower]=useState<"PLN"|"DC">("PLN");
  const [tools,setTools]=useState<Tool[]>(initialTools);
  const [rotating,setRotating]=useState(false);
  const [rotateIdx,setRotateIdx]=useState(1);
  const [logs,setLogs]=useState<string[]>([
    `${nowTime()} - Infrared deteksi suhu naik`,
    `${nowTime()} - Otak turunkan PWM`,
    `${nowTime()} - Tangan buka kran 50%`,
    `${nowTime()} - Mulut: Voice Warning Kuning 1`,
  ]);
  const audioRef=useRef<AudioContext|null>(null);
  const logRef=useRef<HTMLDivElement>(null);

  const addLog=(text:string)=>setLogs(prev=>[`${nowTime()} - ${text}`,...prev].slice(0,12));
  const ensureAudio=()=>{ if(!audioRef.current){ const AC=window.AudioContext || (window as any).webkitAudioContext; if(AC) audioRef.current=new AC(); } if(audioRef.current?.state==="suspended") audioRef.current.resume(); return audioRef.current; };
  const beep=(freq=880,dur=0.13,pause=0.05,count=1)=>{ const ctx=ensureAudio(); if(!ctx) return; let start=ctx.currentTime; for(let i=0;i<count;i++){ const o=ctx.createOscillator(); const g=ctx.createGain(); o.type="square"; o.frequency.value=freq; g.gain.setValueAtTime(0.0001,start); g.gain.exponentialRampToValueAtTime(0.12,start+0.01); g.gain.exponentialRampToValueAtTime(0.0001,start+dur); o.connect(g); g.connect(ctx.destination); o.start(start); o.stop(start+dur+0.02); start+=dur+pause; } };
  const buzzer=()=>beep(180,0.65,0.08,2);
  const voice=(text:string)=>{ try{ const u=new SpeechSynthesisUtterance(text); u.lang="id-ID"; u.rate=1; window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); }catch{ beep(720,0.2,0.08,3); } addLog(`Mulut: ${text}`); };
  const cycleBoiler=()=>{ const next=boilerOrder[(boilerOrder.indexOf(boiler)+1)%boilerOrder.length]; setBoiler(next); addLog(`Status ketel: ${next} - ${boilerInfo[next].label}`); beep(next==="Merah"?240:880,0.16,0.08,next==="Merah"?3:1); };
  const setValve=(idx:number,patch:Partial<Valve>,msg:string)=>{ setValves(v=>v.map((x,i)=>i===idx?{...x,...patch}:x)); addLog(msg); beep(); };

  useEffect(()=>{ const t=setInterval(()=>setClock(nowTime()),1000); return ()=>clearInterval(t); },[]);
  useEffect(()=>{ const t=setInterval(()=>{ setTemp(v=>{ const n=Math.max(286,Math.min(342,Math.round(v+(Math.random()*7-3)))); setTempHistory(h=>[...h,n].slice(-12)); return n; }); setPressure(v=>Math.round((Math.max(7.1,Math.min(9.8,v+(Math.random()*0.3-0.15))))*10)/10); },3000); return ()=>clearInterval(t); },[]);
  useEffect(()=>{ const t=setInterval(()=>{ if(turbineOn){ setRpm(v=>Math.max(0,Math.round(v+(Math.random()*45-22)))); setWatt(v=>Math.max(0,Math.round(v+(Math.random()*90-45)))); } },3500); return ()=>clearInterval(t); },[turbineOn]);
  useEffect(()=>{ if(!rotating) return; const t=setInterval(()=>{ setRotateIdx(v=>v%4+1); setMainCam(v=>v>=5?1:v+1); },2200); return ()=>clearInterval(t); },[rotating]);
  useEffect(()=>{ const t=setInterval(()=>addLog("Sistem cek 4 sudut kamera - semua sisi teramati"),22000); return ()=>clearInterval(t); },[]);
  useEffect(()=>{ logRef.current?.scrollTo({top:0,behavior:"smooth"}); },[logs]);

  const tabs=[{id:1,n:"1",label:"RUANG KERJA / KETEL"},{id:2,n:"2",label:"KRAN + GLASSMETER"},{id:3,n:"3",label:"TURBIN + LISTRIK"},{id:4,n:"4",label:"SEMUA TOOLS 8in1"}];
  const tempPoints=useMemo(()=>tempHistory.map((v,i)=>`${(i/(tempHistory.length-1))*280},${72-((v-285)/65)*62}`).join(" "),[tempHistory]);
  const rpmPoints=useMemo(()=>{ const base=[2350,2600,2480,2780,2680,2820,2740,rpm]; return base.map((v,i)=>`${(i/7)*280},${70-((v-2200)/800)*60}`).join(" "); },[rpm]);
  const volumeColor=volume>210?"#ff3b30":volume>180?"#ffcf24":"#35d7ff";
  const waterPct=Math.round(volume/250*100);
  const mainCamera=cameras.find(c=>c.id===mainCam) || cameras[0];

  const pageTitle=tab===1?"Ruang Kerja Pabrik - Ketel Uap":tab===2?"Stop Kran + Glassmeter Isometrik":tab===3?"Turbin Turbo + Alternator + PLN / DC":"Semua Tools 8in1 - Semua Terkoneksi WiFi";

  return <div data-safe-area-inset-root className="min-h-[100dvh] bg-[var(--bg)] text-[var(--text)] overflow-x-clip" style={{boxSizing:"border-box",paddingTop:"var(--safe-area-inset-top)"}}>
    <header data-safe-area-sticky-top className="sticky top-[var(--safe-area-inset-top)] z-30 border-b-2 border-[var(--line)] bg-[#0d120f]/95 backdrop-blur">
      <div className="max-w-[1480px] mx-auto px-3 sm:px-5 py-2.5 flex flex-wrap items-center gap-x-4 gap-y-2">
        <div className="flex items-center gap-2 min-w-0"><span className="w-9 h-9 grid place-items-center bg-[#2fe36a] text-black rounded-sm"><Gauge size={24}/></span><div className="leading-none"><p className="font-bold tracking-widest text-base sm:text-lg">GENIOS GUARDIAN</p><p className="mono text-[11px] text-[#35d7ff]">NEURAL INDEX</p></div></div>
        <div className="hidden md:flex items-center gap-2 text-sm text-[#9dada2]"><span className="w-2.5 h-2.5 rounded-full bg-[#2fe36a] live-dot"/>Semua Aktif Terpantau</div>
        <div className="ml-auto flex items-center gap-2 sm:gap-3">
          <span className="mono text-base sm:text-xl font-bold">{clock}</span>
          <span className="flex items-center gap-1 bg-[#13281b] border border-[#2fe36a] px-2 py-1 text-xs sm:text-sm font-bold text-[#2fe36a]"><Wifi size={16}/> WiFi: Terkoneksi</span>
        </div>
      </div>
      <nav className="max-w-[1480px] mx-auto px-3 sm:px-5 pb-2 flex gap-2 overflow-x-auto no-scrollbar" aria-label="Halaman utama">
        {tabs.map(t=><button key={t.id} onClick={()=>setTab(t.id)} aria-current={tab===t.id?"page":undefined} className={`shrink-0 min-h-[46px] px-3 sm:px-4 border-2 font-bold text-sm sm:text-base ${tab===t.id?"bg-[#ffcf24] text-black border-[#ffe77a]":"bg-[#171e19] border-[var(--line)]"}`}><span className="mono mr-2">{t.n}</span>{t.label}</button>)}
      </nav>
    </header>

    <main className="max-w-[1480px] mx-auto px-3 sm:px-5 py-4 sm:py-5">
      <div className="flex flex-wrap items-end justify-between gap-2 mb-4"><div><p className="mono text-xs tracking-[0.2em] text-[#35d7ff]">HALAMAN {tab} / 4</p><h1 className="text-[clamp(1.9rem,5vw,3.4rem)] leading-[0.95] font-bold tracking-tight">{pageTitle}</h1></div><span className="mono text-xs sm:text-sm border border-[var(--line)] px-2 py-1">MODE: PANTAU + KONTROL</span></div>

      {tab===1 && <div className="space-y-4">
        <div className="grid lg:grid-cols-5 gap-4">
          <Box title={`KAMERA UTAMA — ${mainCamera.name}`} icon={<Camera size={20}/>} accent="#ff3b30" className="lg:col-span-3">
            <div className="relative h-[260px] sm:h-[330px] bg-[radial-gradient(circle_at_30%_25%,#41574a_0,#17221a_48%,#050806_100%)] border-2 border-[#46534a] overflow-hidden">
              <div className="absolute inset-0 opacity-25" style={{backgroundImage:"linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px)",backgroundSize:"24px 24px"}} />
              <div className="absolute left-[10%] top-[22%] w-[42%] h-[58%] bg-[#6f8578] border-8 border-[#314038] rounded-t-full shadow-2xl"><span className="absolute left-1/2 top-1/3 -translate-x-1/2 text-4xl">🔥</span><span className="steam absolute left-6 -top-2 text-2xl">💨</span><span className="steam absolute right-8 top-0 text-xl" style={{animationDelay:".8s"}}>💨</span></div>
              <div className="absolute right-[8%] top-[12%] w-[28%] h-[72%] bg-[#42574b] border-4 border-[#78897e]"><div className="absolute inset-x-3 top-4 h-2 bg-[#ffcf24]"/><div className="absolute inset-x-3 top-9 h-2 bg-[#2fe36a]"/></div>
              <div className="absolute bottom-0 inset-x-0 h-[18%] bg-[#28372e] border-t-4 border-[#78897e]"/>
              <div className="absolute left-3 top-3 flex items-center gap-1 bg-black/70 px-2 py-1"><span className="w-2.5 h-2.5 rounded-full bg-red-500 live-dot"/> <b className="mono text-xs">LIVE</b></div>
              <span className="absolute right-3 top-3 mono text-xs bg-black/70 px-2 py-1">SUDUT: {angles[angleIdx].toUpperCase()}</span>
              <span className="absolute left-3 bottom-3 bg-black/75 px-2 py-1 font-bold">{mainCamera.name} - {mainCamera.place}</span>
              <div className="absolute left-0 right-0 h-[2px] bg-red-500 scan-line"/>
            </div>
            <div className="grid grid-cols-2 gap-2 mt-3"><Btn onClick={()=>{setAngleIdx(v=>(v+1)%4); beep(1000); addLog(`Kamera utama pindah sudut: ${angles[(angleIdx+1)%4]}`);}}><span className="flex items-center justify-center gap-2"><RefreshCw size={18}/> GANTI SUDUT</span></Btn><Btn variant="cyan" onClick={()=>setFullscreen(true)}><span className="flex items-center justify-center gap-2"><Maximize2 size={18}/> FULLSCREEN</span></Btn></div>
          </Box>

          <Box title="STATUS KETEL" icon={<Flame size={20}/>} accent={boilerInfo[boiler].color} className="lg:col-span-2">
            <button onClick={cycleBoiler} className="w-full text-left border-2 border-[var(--line)] p-3 bg-[#0e140f] active:translate-y-[1px]"><span className="flex items-center justify-between"><b className="text-xl">STATUS: {boiler.toUpperCase()}</b><Lamp color={boilerInfo[boiler].color} size={28}/></span><span className="text-[#9dada2]">{boilerInfo[boiler].label} • {boilerInfo[boiler].desc}</span><span className="block mt-2 text-sm font-bold text-[#35d7ff]">KLIK LAMPU UNTUK GANTI STATUS →</span></button>
            <div className="grid grid-cols-5 gap-1 mt-3">{boilerOrder.map(b=><button key={b} onClick={()=>{setBoiler(b); addLog(`Status ketel dipilih: ${b}`); beep();}} className={`py-2 border-2 text-[11px] font-bold ${boiler===b?"border-white bg-[#28372e]":"border-[var(--line)]"}`}><Lamp color={boilerInfo[b].color} size={16}/><span className="block mt-1 leading-none">{b}</span></button>)}</div>
            <div className="mt-3 space-y-1 text-sm leading-tight"><p><b className="text-[#2fe36a]">● Hijau</b> = Aman</p><p><b className="text-[#ffcf24]">● Kuning 1</b> = Warn Ringan</p><p><b className="text-[#ffb020]">● Kuning 2</b> = Warn Sedang</p><p><b className="text-[#ff8a1d]">● Kuning 3</b> = Diabaikan</p><p><b className="text-[#ff3b30]">● Merah</b> = Emergency</p></div>
            <div className="grid grid-cols-2 gap-2 mt-3"><Btn variant="yellow" onClick={()=>{beep(880,0.12,0.08,2); addLog("BEEP dibunyikan dari ketel");}}>BUNYIKAN BEEP</Btn><Btn variant="red" onClick={()=>voice("Peringatan. Status ketel berubah. Periksa ruang kerja.")}>VOICE WARNING</Btn></div>
          </Box>
        </div>

        <Box title="GRAFIK KECIL — SUHU & TEKANAN" icon={<Activity size={20}/>} accent="#ffcf24"><div className="grid sm:grid-cols-3 gap-4 items-center"><div className="sm:col-span-2"><svg viewBox="0 0 300 80" className="w-full h-[96px] bg-[#0b100c] border border-[var(--line)]" role="img" aria-label="Grafik suhu ketel"><polyline points={tempPoints} fill="none" stroke="#ffcf24" strokeWidth="3"/></svg><p className="mono text-xs text-[#9dada2] mt-1">8 DATA TERAKHIR • °C</p></div><div className="grid grid-cols-2 sm:grid-cols-1 gap-3"><div className="border-2 border-[var(--line)] p-3"><p className="text-sm text-[#9dada2]">SUHU</p><p className="mono text-3xl font-bold text-[#ffcf24]">{temp}°C</p></div><div className="border-2 border-[var(--line)] p-3"><p className="text-sm text-[#9dada2]">TEKANAN</p><p className="mono text-3xl font-bold">{pressure} <span className="text-base">BAR</span></p></div></div></div></Box>

        <div><h2 className="font-bold text-xl mb-2">TURBIN + PIPA — 4 SUDUT</h2><div className="grid grid-cols-2 lg:grid-cols-4 gap-3">{cameras.slice(1).map(c=><MiniCam key={c.id} cam={c} active={mainCam===c.id} onView={()=>{setMainCam(c.id); setTab(1); addLog(`Lihat ${c.name} - ${c.place}`); beep();}} />)}</div></div>
      </div>}

      {tab===2 && <div className="space-y-4">
        <Box title="KONTROL KRAN" icon={<Droplets size={20}/>} accent="#35d7ff"><div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">{valves.map((v,i)=><article key={v.code} className="border-2 border-[var(--line)] p-3 bg-[#0e140f]"><div className="flex justify-between"><span className="mono text-xs text-[#35d7ff]">{v.code}</span><Lamp color={v.open?"#2fe36a":"#ff3b30"} size={16}/></div><h3 className="font-bold leading-tight mt-1 min-h-[40px]">{v.name}</h3><p className="mono text-sm">STATUS: <b className={v.open?"text-[#2fe36a]":"text-[#ff3b30]"}>{v.open?"TERBUKA":"TERTUTUP"}</b></p><p className="mono text-sm">MODE: <b>{v.mode}</b> • ALIRAN {v.flow}</p><div className="grid grid-cols-3 gap-1 mt-3"><Btn className="!px-1 !text-sm" variant="green" onClick={()=>setValve(i,{open:true,flow:"82%"},`${v.name} dibuka`)}>BUKA</Btn><Btn className="!px-1 !text-sm" variant="red" onClick={()=>setValve(i,{open:false,flow:"0%"},`${v.name} ditutup`)}>TUTUP</Btn><Btn className="!px-1 !text-sm" variant="cyan" onClick={()=>{const modes:ValveMode[]=["OTOMATIS","MANUAL","HYBRID","REMOTE"]; const next=modes[(modes.indexOf(v.mode)+1)%4]; setValve(i,{mode:next},`${v.name} mode ${next}`);}}>AUTO</Btn></div></article>)}</div></Box>

        <div className="grid lg:grid-cols-5 gap-4">
          <Box title="GLASSMETER ISOMETRIK" icon={<Gauge size={20}/>} accent="#35d7ff" className="lg:col-span-3">
            <div className="flex flex-col sm:flex-row gap-4 items-center"><div className="relative w-[150px] h-[250px] border-4 border-[#78897e] bg-[#0b100c] overflow-hidden shrink-0" style={{transform:"skewX(-4deg)"}}><div className="absolute bottom-0 inset-x-0 transition-all duration-300" style={{height:`${waterPct}%`,background:volumeColor}}/><div className="absolute inset-0 flex flex-col justify-between py-2 px-1 mono text-[10px]">{[250,200,150,100,50,0].map(n=><span key={n} className="border-t border-white/40">— {n}L</span>)}</div><span className="absolute top-2 right-2 text-xs bg-black/70 px-1">AIR 3/5</span></div><div className="flex-1 w-full"><p className="mono text-2xl sm:text-3xl font-bold">VOLUME: <span style={{color:volumeColor}}>{volume}L / 250L</span></p><p className="font-bold text-[#35d7ff]">Terdeteksi Infrared • Meta AI Mata</p><p className="text-[#9dada2]">Geser slider untuk simulasi volume. Warna air berubah saat bahaya.</p><label className="block mt-4 font-bold" htmlFor="volume">SIMULASI VOLUME <input id="volume" type="range" min="0" max="250" value={volume} onChange={e=>{setVolume(Number(e.target.value));}} /></label><div className="flex justify-between mono text-xs"><span>0L</span><span>125L</span><span>250L</span></div><p className="mt-3 font-bold" style={{color:volumeColor}}>{volume>210?"⚠ VOLUME BAHAYA — CEK BUANG":volume>180?"⚠ VOLUME TINGGI — WASPADA":"✓ VOLUME AMAN"}</p></div></div>
          </Box>
          <Box title="BEEP / BUZZER" icon={<Volume2 size={20}/>} accent="#ffcf24" className="lg:col-span-2"><p className="text-[#9dada2]">Beep pendek = info. Buzzer panjang = warning. Voice = perintah suara.</p><div className="grid gap-2 mt-3"><Btn variant="yellow" onClick={()=>{beep(880,0.12,0.08,2); addLog("Tes beep berhasil");}}>TES BEEP</Btn><Btn variant="red" onClick={()=>{buzzer(); addLog("Tes buzzer berhasil");}}>TES BUZZER</Btn><Btn variant="cyan" onClick={()=>voice("Tes voice. Glassmeter terukur infrared.")}>TES VOICE</Btn></div><p className="mono text-xs mt-3">SPEAKER: AKTIF • VOLUME 80%</p></Box>
        </div>
      </div>}

      {tab===3 && <div className="space-y-4">
        <div className="grid lg:grid-cols-2 gap-4">
          <Box title="KONTROL TURBIN" icon={<Fan size={20}/>} accent="#2fe36a"><div className="flex items-center gap-4"><div className={`w-20 h-20 rounded-full border-4 border-dashed border-[#2fe36a] grid place-items-center text-3xl ${turbineOn?"spin-slow":""}`} aria-hidden>⚙</div><div><p className="text-sm text-[#9dada2]">PUTARAN</p><p className="mono text-4xl font-bold">{turbineOn?rpm:0} <span className="text-base">RPM</span></p><p className="font-bold">PWM: {pwm}% • <span className={turbineOn?"text-[#2fe36a]":"text-[#ff3b30]"}>{turbineOn?"JALAN":"BERHENTI"}</span></p></div><Lamp color={turbineOn?"#2fe36a":"#ff3b30"} size={24}/></div><svg viewBox="0 0 300 80" className="w-full h-[86px] bg-[#0b100c] border border-[var(--line)] mt-3" role="img" aria-label="Grafik RPM"><polyline points={rpmPoints} fill="none" stroke="#2fe36a" strokeWidth="3"/></svg><div className="grid grid-cols-2 sm:grid-cols-4 gap-2 mt-3"><Btn variant="green" onClick={()=>{setTurbineOn(true); setRpm(2800); addLog("Turbin START"); beep(900,0.12,0.05,2);}}>START</Btn><Btn variant="red" onClick={()=>{setTurbineOn(false); setRpm(0); addLog("Turbin STOP"); beep(300,0.2,0.05,2);}}>STOP</Btn><Btn onClick={()=>{setPwm(v=>Math.max(0,v-10)); setRpm(v=>Math.max(0,v-180)); addLog("PWM dikurangi 10%"); beep(650);}}>KURANGI PWM</Btn><Btn variant="cyan" onClick={()=>{setPwm(v=>Math.min(100,v+10)); setRpm(v=>Math.min(3400,v+180)); addLog("PWM ditambah 10%"); beep(1100);}}>TAMBAH PWM</Btn></div></Box>
          <Box title="ALTERNATOR + DC" icon={<Zap size={20}/>} accent="#ffcf24"><p className="mono text-4xl font-bold">{watt} <span className="text-lg">WATT</span></p><p className="text-[#9dada2]">Output alternator saat ini.</p><div className="mt-4 space-y-3"><div><div className="flex justify-between font-bold"><span>PLN</span><span className="text-[#2fe36a]">ON • 220V</span></div><div className="h-4 bg-[#222d25] border border-[var(--line)]"><div className="h-full bg-[#2fe36a]" style={{width:"86%"}}/></div></div><div><div className="flex justify-between font-bold"><span>DC</span><span>{watt}W</span></div><div className="h-4 bg-[#222d25] border border-[var(--line)]"><div className="h-full bg-[#ffcf24]" style={{width:`${Math.min(100,watt/35)}%`}}/></div></div></div><p className="mt-3 bg-[#1d2620] border border-[var(--line)] p-2 font-bold">SUMBER AKTIF: {power} • CADANGAN SIAP</p></Box>
        </div>
        <Box title="INSTALASI LISTRIK" icon={<Lightbulb size={20}/>} accent="#35d7ff"><div className="grid sm:grid-cols-2 gap-3"><div className="border-2 border-[var(--line)] p-3 flex gap-3"><Lamp color="#2fe36a" size={24}/><div className="flex-1"><h3 className="font-bold text-xl">PLN</h3><p className="text-[#9dada2]">Jalur utama • 220V • Stabil</p><div className="flex flex-wrap gap-2 mt-3"><Btn onClick={()=>{beep(); addLog("Cek PLN: normal");}}>CEK</Btn><Btn variant="cyan" onClick={()=>{setPower("PLN"); addLog("Pindah ke PLN"); beep(1000);}}>PINDAH KE PLN</Btn></div></div></div><div className="border-2 border-[var(--line)] p-3 flex gap-3"><Lamp color="#ffcf24" size={24}/><div className="flex-1"><h3 className="font-bold text-xl">DC</h3><p className="text-[#9dada2]">Alternator • {watt}W • Siaga</p><div className="flex flex-wrap gap-2 mt-3"><Btn onClick={()=>{beep(); addLog("Cek DC: normal");}}>CEK</Btn><Btn variant="yellow" onClick={()=>{setPower("DC"); addLog("Pindah ke DC"); beep(900);}}>PINDAH KE DC</Btn></div></div></div></div></Box>
      </div>}

      {tab===4 && <div className="space-y-4">
        <div className="flex flex-wrap gap-2"><Btn variant={rotating?"red":"green"} onClick={()=>{setRotating(v=>!v); addLog(rotating?"Kamera bergantian berhenti":"Kamera bergantian: semua sisi dipantau"); beep();}}><span className="flex items-center gap-2"><RefreshCw size={18}/> {rotating?"HENTIKAN KAMERA BERGANTIAN":"GANTI KE KAMERA BERGANTIAN"}</span></Btn><span className="self-center font-bold">MODE: {rotating?`KAMERA ${rotateIdx} / 4 — SECURITY AKTIF`:"MANUAL"}</span></div>
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">{tools.map((t,i)=><article key={t.id} className="border-2 border-[var(--line)] bg-[var(--surface)] p-3"><div className="flex justify-between items-start"><span className="mono text-2xl font-bold text-[#35d7ff]">{String(t.id).padStart(2,"0")}</span><Lamp color={t.light} size={18}/></div><h3 className="font-bold text-lg leading-tight mt-1">{t.name}</h3><p className="text-sm text-[#9dada2] leading-tight min-h-[34px]">{t.detail}</p><p className="mono font-bold mt-1">{t.value}</p><p className="text-xs font-bold">{t.active?"● AKTIF":"○ SIAGA"}</p><div className="grid grid-cols-3 gap-1 mt-2"><Btn className="!px-1 !text-[13px]" onClick={()=>{setTools(ts=>ts.map(x=>x.id===t.id?{...x,active:!x.active}:x)); addLog(`Kontrol ${t.name}: ${t.active?"siaga":"aktif"}`); beep();}}>KONTROL</Btn><Btn className="!px-1 !text-[13px]" variant="cyan" onClick={()=>{setMainCam((i%5)+1); setTab(1); addLog(`Lihat kamera ${t.name}`); beep();}}>LIHAT KAMERA</Btn><Btn className="!px-1 !text-[13px]" variant="yellow" onClick={()=>{beep(880,0.1,0.06,2); addLog(`Beep ${t.name}`);}}>BEEP</Btn></div></article>)}</div>
        <Box title="CCTV / SECURITY — RUANG KERJA" icon={<Camera size={20}/>} accent="#ff3b30"><p className="font-bold mb-3">CCTV Ruang Kerja - Security - Semua Sisi Teramati {rotating?"• BERGANTIAN AKTIF":""}</p><div className="grid grid-cols-2 lg:grid-cols-4 gap-3">{cameras.slice(1).map(c=><MiniCam key={c.id} cam={c} compact active={rotating && rotateIdx===c.id-1} onView={()=>{setMainCam(c.id); setTab(1);}} />)}</div></Box>
      </div>}

      <section className="mt-5 border-2 border-[var(--line)] bg-[#10150f]">
        <div className="flex items-center justify-between px-3 py-2 border-b-2 border-[var(--line)]"><h2 className="font-bold flex items-center gap-2"><CheckCircle2 size={18}/> LOG OTOMATIS — NEURAL INDEX</h2><span className="mono text-xs">LIVE</span></div>
        <div ref={logRef} className="p-3 max-h-[220px] overflow-y-auto space-y-1">{logs.map((l,i)=><p key={`${l}-${i}`} className="mono text-[13px] sm:text-sm leading-snug border-b border-[#1d2620] pb-1 [overflow-wrap:anywhere]">{l}</p>)}</div>
        <div className="p-3 border-t-2 border-[var(--line)] bg-[#171e19] font-bold">10:02 - Infrared deteksi suhu naik - Otak turunkan PWM - Tangan buka kran 50% - Mulut: Voice Warning Kuning 1</div>
      </section>
      <p className="text-center text-[#9dada2] text-sm mt-4">GENIOS Guardian • Ketel uap prioritas utama • Turbin + pipa dipantau 4 sudut • Semua tools terkoneksi WiFi</p>
    </main>

    {fullscreen && <div className="fixed inset-0 z-50 overflow-y-auto bg-black/90 pt-[max(1rem,var(--safe-area-inset-top))] pb-6 px-3"><div className="min-h-full flex items-center justify-center"><div className="w-full max-w-5xl bg-[#121713] border-2 border-[var(--line)] p-3"><div className="flex justify-between items-center mb-3"><h2 className="font-bold text-xl">{mainCamera.name} - {mainCamera.place} • FULLSCREEN</h2><button onClick={()=>setFullscreen(false)} className="min-h-[44px] min-w-[44px] grid place-items-center border-2 border-[var(--line)]" aria-label="Tutup fullscreen"><X/></button></div><div className="relative h-[62vh] min-h-[300px] bg-[radial-gradient(circle_at_30%_25%,#41574a_0,#17221a_48%,#050806_100%)] border-2 border-[#46534a] overflow-hidden"><div className="absolute left-[12%] top-[20%] w-[40%] h-[58%] bg-[#6f8578] border-8 border-[#314038] rounded-t-full"><span className="absolute left-1/2 top-1/3 -translate-x-1/2 text-6xl">🔥</span></div><div className="absolute left-3 top-3 flex gap-1 bg-black/70 px-2 py-1"><span className="w-2.5 h-2.5 rounded-full bg-red-500 live-dot"/><b>LIVE</b></div><span className="absolute left-3 bottom-3 bg-black/75 px-2 py-1 font-bold">SUDUT: {angles[angleIdx].toUpperCase()}</span><div className="absolute left-0 right-0 h-[2px] bg-red-500 scan-line"/></div><div className="grid grid-cols-2 gap-2 mt-3"><Btn onClick={()=>setAngleIdx(v=>(v+1)%4)}>GANTI SUDUT</Btn><Btn variant="red" onClick={()=>setFullscreen(false)}>TUTUP</Btn></div></div></div></div>}
  </div>;
}
