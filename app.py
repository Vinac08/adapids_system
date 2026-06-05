from flask import Flask, jsonify, request, render_template_string
from ids_engine import ControlledIDSEngine

app = Flask(__name__)
engine = ControlledIDSEngine()

PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>ADAPIDS Controlled Lab</title>
<style>
:root{
--bg:#0a0c10;--surface:#111419;--border:#1e2330;
--green:#00ff88;--red:#ff3b5c;--amber:#ffb340;
--blue:#3b8cff;--purple:#a855f7;--cyan:#22d3ee;
--text:#c8d0e0;--muted:#5a6478;--bright:#eaf0ff;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:Consolas,monospace;font-size:13px}
.header{background:var(--surface);border-bottom:1px solid var(--border);padding:14px 18px;display:flex;justify-content:space-between}
.logo{font-size:18px;font-weight:bold;color:var(--bright)}
.logo span{color:var(--green)}
.status{color:var(--green);font-size:12px;margin-top:5px}
.header-stats{display:flex;gap:35px;text-align:right}
.stat-value{font-size:18px;color:var(--bright);font-weight:bold}
.stat-label{font-size:10px;color:var(--muted);text-transform:uppercase}
.url-box{padding:14px 18px;background:#0f1218;border-bottom:1px solid var(--border);display:flex;gap:10px;flex-wrap:wrap}
input,select{background:#07090d;border:1px solid var(--border);color:var(--bright);padding:10px;border-radius:6px;font-family:Consolas,monospace}
input{flex:1;min-width:260px}
select{min-width:190px}
button{background:rgba(59,140,255,.12);border:1px solid rgba(59,140,255,.4);color:var(--blue);padding:10px 14px;border-radius:6px;cursor:pointer;font-family:Consolas,monospace}
button:hover{background:rgba(59,140,255,.25)}
button.green{background:rgba(0,255,136,.12);border:1px solid rgba(0,255,136,.4);color:var(--green)}
button.red{background:rgba(255,59,92,.12);border:1px solid rgba(255,59,92,.4);color:var(--red)}
.main{display:grid;grid-template-columns:1fr 350px;min-height:calc(100vh - 130px)}
.left{border-right:1px solid var(--border)}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--border)}
.metric{padding:16px;border-right:1px solid var(--border)}
.metric-value{font-size:24px;font-weight:bold}
.metric-label{color:var(--muted);font-size:11px;text-transform:uppercase}
.section{padding:16px;border-bottom:1px solid var(--border)}
.section-title{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:1px;margin-bottom:12px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.card{background:rgba(255,255,255,.03);border:1px solid var(--border);padding:12px;border-radius:8px}
.card-title{color:var(--cyan);font-size:11px;margin-bottom:6px}
.card-value{color:var(--bright);font-size:22px;font-weight:bold}
.progress-row{display:grid;grid-template-columns:95px 1fr 55px;gap:10px;align-items:center;margin:8px 0}
.bar{height:7px;background:var(--border);border-radius:5px;overflow:hidden}
.fill{height:100%;border-radius:5px}
.badge{display:inline-block;margin-top:10px;padding:5px 10px;border-radius:5px;font-size:11px;font-weight:bold}
.active{background:rgba(0,255,136,.12);border:1px solid rgba(0,255,136,.4);color:var(--green)}
.training{background:rgba(168,85,247,.12);border:1px solid rgba(168,85,247,.4);color:var(--purple)}
.paused{background:rgba(255,179,64,.12);border:1px solid rgba(255,179,64,.4);color:var(--amber)}
.feed-header,.event{display:grid;grid-template-columns:75px 100px 120px 1fr 85px 80px;padding:8px 16px;border-bottom:1px solid var(--border);gap:7px}
.feed-header{color:var(--muted);font-size:10px;text-transform:uppercase}
#feed{max-height:420px;overflow-y:auto}
.event.critical{border-left:3px solid var(--red);background:rgba(255,59,92,.05)}
.event.high{border-left:3px solid var(--amber)}
.event.medium{border-left:3px solid var(--blue)}
.event.low{border-left:3px solid var(--muted)}
.pill{padding:3px 7px;border-radius:4px;text-align:center;font-size:10px;text-transform:uppercase;font-weight:bold}
.pill-critical{background:rgba(255,59,92,.15);color:var(--red)}
.pill-high{background:rgba(255,179,64,.15);color:var(--amber)}
.pill-medium{background:rgba(59,140,255,.15);color:var(--blue)}
.pill-low{background:rgba(90,100,120,.15);color:var(--muted)}
.right{background:#0c0f14}
.dist-row{display:grid;grid-template-columns:105px 1fr 35px;gap:8px;align-items:center;margin:8px 0}
#logs{max-height:260px;overflow-y:auto}
.log-entry{padding:5px 0;border-bottom:1px solid rgba(30,35,48,.7);font-size:11px;color:var(--muted)}
canvas{width:100%;height:160px;background:#07090d;border:1px solid var(--border);border-radius:8px}
.lab-note{color:var(--muted);line-height:1.5}
.footer{padding:12px 18px;background:var(--surface);border-top:1px solid var(--border);display:flex;justify-content:space-between;color:var(--muted);gap:12px;flex-wrap:wrap}
.footer span{color:var(--bright)}
@media(max-width:950px){.main{grid-template-columns:1fr}.metrics{grid-template-columns:repeat(2,1fr)}.header{display:block}.header-stats{text-align:left;margin-top:10px}.feed-header,.event{grid-template-columns:1fr 1fr}.feed-header div:nth-child(n+3),.event div:nth-child(n+3){font-size:12px}}
</style>
</head>
<body>

<div class="header">
  <div>
    <div class="logo">ADAP<span>IDS</span> Controlled Learning Lab</div>
    <div class="status">Controlled attack simulation + behavior-based IDS + continual learning</div>
  </div>
  <div class="header-stats">
    <div><div class="stat-value" id="rps">0</div><div class="stat-label">Requests/s</div></div>
    <div><div class="stat-value" id="threats">0</div><div class="stat-label">Detected</div></div>
    <div><div class="stat-value" id="uptime">00:00:00</div><div class="stat-label">Uptime</div></div>
  </div>
</div>

<div class="url-box">
  <input id="labName" placeholder="Controlled environment name, example: Internal Lab Network" value="Internal Lab Network">
  <select id="scenario">
    <option value="normal">Normal Traffic</option>
    <option value="portscan">Simulate Port Scan</option>
    <option value="bruteforce">Simulate Brute Force</option>
    <option value="sql">Simulate SQL Injection</option>
    <option value="ddos">Simulate DDoS Flood</option>
    <option value="xss">Simulate XSS Attack</option>
    <option value="zeroday">Simulate Unknown / Zero-Day</option>
    <option value="mixed">Mixed Attack Wave</option>
  </select>
  <button class="green" onclick="startLab()">Start Lab</button>
  <button onclick="applyScenario()">Apply Scenario</button>
  <button id="pauseBtn" onclick="toggleTracking()">Pause</button>
  <button class="red" onclick="incrementalLearning()">Incremental Learning Update</button>
</div>

<div class="main">
<div class="left">

<div class="metrics">
  <div class="metric"><div class="metric-value" id="accuracy" style="color:var(--green)">94.0%</div><div class="metric-label">Detection Accuracy</div></div>
  <div class="metric"><div class="metric-value" id="drift" style="color:var(--amber)">0.0</div><div class="metric-label">Drift Score</div></div>
  <div class="metric"><div class="metric-value" id="version" style="color:var(--cyan)">v1</div><div class="metric-label">Model Version</div></div>
  <div class="metric"><div class="metric-value" id="samples" style="color:var(--purple)">600</div><div class="metric-label">Learning Buffer</div></div>
</div>

<div class="section">
  <div class="section-title">Continual Learning Engine</div>
  <div class="cards">
    <div class="card"><div class="card-title">Active Detector</div><div class="card-value" id="activeAcc">94.0%</div><div id="activeName">BehaviorRules+OnlineMemory-v1</div></div>
    <div class="card"><div class="card-title">Adaptation State</div><div class="card-value" id="adaptState">Stable</div><div id="adaptDesc">Known attack patterns recognized</div></div>
    <div class="card"><div class="card-title">Static IDS Baseline</div><div class="card-value" id="staticAcc">94.0%</div><div>Shows degradation when attacks evolve</div></div>
    <div class="card"><div class="card-title">Forgetting Rate</div><div class="card-value" id="forgetting">4.5%</div><div id="retention">Knowledge retention: 95.5%</div></div>
  </div>
  <div id="progress"></div>
  <div id="badge" class="badge paused">⏸ PAUSED</div>
</div>

<div class="section">
  <div class="section-title">Detected Intrusion Events</div>
  <div class="feed-header"><div>Time</div><div>Source</div><div>Detected Type</div><div>Evidence</div><div>Conf.</div><div>Severity</div></div>
  <div id="feed"></div>
</div>

</div>

<div class="right">
  <div class="section">
    <div class="section-title">Adaptive vs Static Accuracy / Drift</div>
    <canvas id="chart" width="330" height="170"></canvas>
  </div>
  <div class="section"><div class="section-title">Attack Distribution</div><div id="distribution"></div></div>
  <div class="section">
    <div class="section-title">Learning Log</div>
    <div id="logs"></div>
  </div>
  <div class="section">
    <div class="section-title">Lab Meaning</div>
    <div class="lab-note">
      This project runs a safe controlled IDS lab. The app creates measurable attack behaviors
      such as request bursts, login failures, port sweeps, suspicious payloads and unknown patterns.
      It compares a static IDS baseline with an adaptive IDS. When attacks evolve, drift increases and
      the static model degrades. Incremental learning uses PyTorch neural training, replay memory, and
      optional Avalanche Replay strategy to improve novel-attack recall while reducing catastrophic forgetting.
    </div>
  </div>
</div>
</div>

<div class="footer">
  <div>Environment: <span id="targetLabel">not started</span></div>
  <div>Scenario: <span id="mode">Paused</span></div>
  <div>Blocked: <span id="blocked">0</span></div>
  <div>Alerted: <span id="alerted">0</span></div>
  <div>Evolution Stage: <span id="evolution">0</span></div>
</div>

<script>
let accHistory = [];
let staticHistory = [];
let driftHistory = [];

function setText(id,v){document.getElementById(id).textContent=v;}
function pct(v){return Number(v).toFixed(1)+"%";}

function startLab(){
  document.getElementById("feed").innerHTML="";
  document.getElementById("distribution").innerHTML="";
  document.getElementById("logs").innerHTML="";
  accHistory=[]; staticHistory=[]; driftHistory=[];
  fetch("/start_lab",{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({name:document.getElementById("labName").value})
  }).then(()=>updateState());
}

function applyScenario(){
  fetch("/scenario",{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({scenario:document.getElementById("scenario").value})
  }).then(()=>updateState());
}

function toggleTracking(){
  fetch("/toggle",{method:"POST"}).then(()=>updateState());
}

function incrementalLearning(){
  fetch("/learn",{method:"POST"}).then(()=>updateState());
}

function renderProgress(s){
  let rows=[
    ["Precision",s.precision,"var(--green)"],
    ["Recall",s.recall,"var(--cyan)"],
    ["F1 Score",s.f1,"var(--blue)"],
    ["Novel Recall",s.novel_recall,"var(--purple)"],
    ["Static Novel",s.static_novel_recall,"var(--amber)"],
    ["Retention",s.retained_knowledge,"var(--green)"]
  ];
  document.getElementById("progress").innerHTML=rows.map(r=>`
    <div class="progress-row">
      <div>${r[0]}</div>
      <div class="bar"><div class="fill" style="width:${r[1]}%;background:${r[2]}"></div></div>
      <div>${pct(r[1])}</div>
    </div>
  `).join("");
}

function renderDist(d){
  let entries=Object.entries(d);
  let max=Math.max(...entries.map(e=>e[1]),1);
  document.getElementById("distribution").innerHTML=entries.map(([k,v])=>`
    <div class="dist-row">
      <div>${k}</div>
      <div class="bar"><div class="fill" style="width:${(v/max)*100}%;background:var(--blue)"></div></div>
      <div>${v}</div>
    </div>
  `).join("");
}

function renderLogs(logs){
  document.getElementById("logs").innerHTML=logs.map(l=>`
    <div class="log-entry">${l.time} <b>${l.message}</b></div>
  `).join("");
}

function renderEvent(e){
  if(!e)return;
  let feed=document.getElementById("feed");
  let div=document.createElement("div");
  div.className="event "+e.severity;
  div.innerHTML=`
    <div>${e.time}</div>
    <div style="color:var(--cyan)">${e.source_ip}</div>
    <div>${e.prediction}</div>
    <div>${e.evidence}</div>
    <div>${e.confidence}%</div>
    <div class="pill pill-${e.severity}">${e.severity}</div>
  `;
  feed.insertBefore(div,feed.firstChild);
  while(feed.children.length>60){feed.removeChild(feed.lastChild);}
}

function drawChart(s){
  if(!s.tracking)return;
  accHistory.push(s.accuracy);
  staticHistory.push(s.static_accuracy);
  driftHistory.push(s.drift_score);
  if(accHistory.length>40){accHistory.shift();staticHistory.shift();driftHistory.shift();}

  let c=document.getElementById("chart");
  let ctx=c.getContext("2d");
  ctx.clearRect(0,0,c.width,c.height);

  ctx.strokeStyle="#263044";
  ctx.lineWidth=1;
  for(let y=15;y<c.height;y+=25){
    ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(c.width,y); ctx.stroke();
  }

  // accuracy line
  ctx.strokeStyle="#00ff88";
  ctx.lineWidth=2;
  ctx.beginPath();
  accHistory.forEach((v,i)=>{
    let x=i*(c.width/Math.max(accHistory.length-1,1));
    let y=c.height-((v-75)/25)*c.height;
    if(i===0)ctx.moveTo(x,y); else ctx.lineTo(x,y);
  });
  ctx.stroke();

  // static baseline line
  ctx.strokeStyle="#3b8cff";
  ctx.lineWidth=2;
  ctx.beginPath();
  staticHistory.forEach((v,i)=>{
    let x=i*(c.width/Math.max(staticHistory.length-1,1));
    let y=c.height-((v-65)/35)*c.height;
    if(i===0)ctx.moveTo(x,y); else ctx.lineTo(x,y);
  });
  ctx.stroke();

  // drift line
  ctx.strokeStyle="#ffb340";
  ctx.lineWidth=2;
  ctx.beginPath();
  driftHistory.forEach((v,i)=>{
    let x=i*(c.width/Math.max(driftHistory.length-1,1));
    let y=c.height-(v/10)*c.height;
    if(i===0)ctx.moveTo(x,y); else ctx.lineTo(x,y);
  });
  ctx.stroke();

  ctx.fillStyle="#00ff88"; ctx.fillText("Adaptive", 8, 14);
  ctx.fillStyle="#3b8cff"; ctx.fillText("Static", 85, 14);
  ctx.fillStyle="#ffb340"; ctx.fillText("Drift", 145, 14);
}

function updateState(){
  fetch("/state")
    .then(r=>r.json())
    .then(s=>{
      setText("rps",s.requests_per_second);
      setText("threats",s.threats);
      setText("uptime",s.uptime);
      setText("accuracy",pct(s.accuracy));
      setText("drift",Number(s.drift_score).toFixed(1));
      setText("version","v"+s.model_version);
      setText("samples",s.learning_buffer);
      setText("activeAcc",pct(s.accuracy));
      setText("activeName",(s.framework || "PyTorch replay")+" v"+s.model_version+" | round "+s.adaptation_round);
      setText("staticAcc",pct(s.static_accuracy));
      setText("forgetting",pct(s.forgetting_rate));
      setText("retention","Knowledge retention: "+pct(s.retained_knowledge)+" | replay memory: "+s.replay_memory);
      setText("evolution",s.evolution_stage);
      setText("adaptState",s.adaptation_state);
      setText("adaptDesc",s.adaptation_desc);
      setText("targetLabel",s.environment_name||"not started");
      setText("mode",s.tracking?s.scenario_label:"Paused");
      setText("blocked",s.blocked);
      setText("alerted",s.alerted);

      document.getElementById("pauseBtn").textContent=s.tracking?"Pause":"Resume";

      let badge=document.getElementById("badge");
      if(s.learning){
        badge.className="badge training";
        badge.textContent="⟳ INCREMENTAL LEARNING";
      }else if(s.tracking){
        badge.className="badge active";
        badge.textContent="● ACTIVE LAB";
      }else{
        badge.className="badge paused";
        badge.textContent="⏸ PAUSED";
      }

      renderProgress(s);
      renderDist(s.attack_distribution);
      renderLogs(s.learning_log);
      renderEvent(s.latest_event);
      drawChart(s);
    });
}

setInterval(updateState,1000);
updateState();
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(PAGE)

@app.route("/state")
def state():
    return jsonify(engine.tick())

@app.route("/start_lab", methods=["POST"])
def start_lab():
    data = request.get_json() or {}
    return jsonify(engine.start_lab(data.get("name", "Internal Lab Network")))

@app.route("/scenario", methods=["POST"])
def scenario():
    data = request.get_json() or {}
    return jsonify(engine.set_scenario(data.get("scenario", "normal")))

@app.route("/toggle", methods=["POST"])
def toggle():
    return jsonify(engine.toggle_tracking())

@app.route("/learn", methods=["POST"])
def learn():
    return jsonify(engine.start_incremental_learning())

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
