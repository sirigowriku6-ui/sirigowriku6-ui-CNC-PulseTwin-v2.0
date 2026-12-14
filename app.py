from flask import Flask, jsonify, render_template_string
import random
import time

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CNC PulseTwin v2.0 - Python</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:Arial,sans-serif}
body{background:#0b1220;color:#fff;display:flex;min-height:100vh}
.sidebar{width:230px;background:#0f172a;padding:20px}
.sidebar h2{font-size:20px} .sidebar p{font-size:12px;color:#94a3b8;margin:5px 0 25px}
.menu{list-style:none} .menu li{padding:11px 12px;border-radius:8px;color:#cbd5e1;font-size:14px}
.menu li.active{background:#1e293b;color:#fff;border-left:3px solid #3b82f6}
.main{flex:1;padding:20px}
.topbar{display:flex;justify-content:space-between;margin-bottom:20px}
.topbar input{background:#1e293b;border:none;padding:10px 14px;border-radius:8px;color:#fff;width:280px;outline:none}
.live{background:#14532d;color:#4ade80;padding:6px 12px;border-radius:20px;font-size:13px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:15px;margin-bottom:18px}
.kpi{background:#111a2e;padding:16px;border-radius:12px}
.kpi small{color:#94a3b8} .kpi h2{font-size:26px;margin:8px 0 4px}
.green{color:#22c55e} .orange{color:#f97316} .blue{color:#38bdf8}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:15px;margin-bottom:15px}
.card{background:#111a2e;padding:16px;border-radius:12px}
.card h3{font-size:16px} .card p{font-size:12px;color:#94a3b8;margin:6px 0 12px}
canvas{width:100%!important;height:220px!important}
.machine{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid #1e293b}
.bar{height:8px;background:#1e293b;border-radius:10px;width:180px;margin-top:6px;overflow:hidden}
.fill{height:100%;background:#22c55e}
.badge{font-size:11px;padding:4px 8px;border-radius:20px}
.badge.green{background:#14532d;color:#4ade80} .badge.orange{background:#7c2d12;color:#fb923c} .badge.blue{background:#1e3a8a;color:#93c5fd}
.insight{background:#1e293b;padding:12px;border-radius:10px;margin-bottom:10px;font-size:13px;line-height:1.5}
@media(max-width:900px){.sidebar{display:none}.kpis,.grid2{grid-template-columns:1fr 1fr}}
</style>
</head>
<body>
<div class="sidebar">
<h2>CNC PulseTwin</h2><p>Smart Digital Twin v2.0 • Python</p>
<ul class="menu"><li class="active">📊 Dashboard</li><li>⚙️ Machines</li><li>📈 Analytics</li><li>🔧 Maintenance</li><li>🏭 Production</li><li>✅ Quality</li><li>🔔 Alerts</li><li>⚙️ Settings</li></ul>
</div>
<div class="main">
<div class="topbar"><input placeholder="Search machines, alerts..."><span class="live">● LIVE - PYTHON</span></div>
<h1>Manufacturing Dashboard</h1><p style="color:#94a3b8;font-size:13px;margin:5px 0 18px">Real-time monitoring of CNC operations • Python + Flask Backend</p>
<div class="kpis">
<div class="kpi"><small>Machine Health</small><h2><span id="kpiHealth">94</span>%</h2><span class="green">▲ 2.4% vs last week</span></div>
<div class="kpi"><small>Spindle Speed</small><h2><span id="kpiSpindle">8250</span> RPM</h2><span class="blue">Target: 8500 RPM</span></div>
<div class="kpi"><small>Temperature</small><h2><span id="kpiTemp">68.4</span>°C</h2><span class="orange">▲ Normal range</span></div>
<div class="kpi"><small>OEE</small><h2><span id="kpiOee">87.2</span>%</h2><span class="green">▲ 1.8% vs yesterday</span></div>
</div>
<div class="card" style="margin-bottom:15px"><h3>Live Machine Telemetry — LIVE GRAPH (Python API)</h3><p>Data coming from Python /api/telemetry every second</p>
<div class="grid2"><div><canvas id="chSpindle"></canvas></div><div><canvas id="chTemp"></canvas></div><div><canvas id="chVib"></canvas></div><div><canvas id="chPower"></canvas></div></div>
</div>
<div class="grid2">
<div class="card"><h3>Machine Status</h3><p>4 active machines</p>
<div class="machine"><div><b>CNC-001</b><div class="bar"><div class="fill" style="width:92%"></div></div></div><span class="badge green">Running</span></div>
<div class="machine"><div><b>CNC-002</b><div class="bar"><div class="fill" style="width:76%;background:#f97316"></div></div></div><span class="badge orange">Maintenance</span></div>
<div class="machine"><div><b>CNC-003</b><div class="bar"><div class="fill" style="width:88%"></div></div></div><span class="badge green">Running</span></div>
<div class="machine"><div><b>CNC-004</b><div class="bar"><div class="fill" style="width:64%;background:#3b82f6"></div></div></div><span class="badge blue">Idle</span></div>
</div>
<div class="card"><h3>🤖 AI-Powered Insights</h3><p>Predictive alerts</p>
<div class="insight"><b>⚠ Spindle Bearing Wear Detected</b><br>CNC-002 shows 23% increase in vibration. Schedule maintenance within 48 hours.</div>
<div class="insight"><b>✓ Tool Life Optimization</b><br>Current tool can run 12 more hours before replacement. Efficiency +8%.</div>
<div class="insight"><b>📊 Energy Saving Opportunity</b><br>Reduce idle power by 15% during shift changes. Save ~$2,400/month.</div>
</div>
</div>
</div>
<script>
function liveChart(id,label,color){
return new Chart(document.getElementById(id),{type:'line',data:{labels:[],[STRIPPED]
options:{animation:false,plugins:{legend:{labels:{color:'#fff'}}},scales:{x:{ticks:{color:'#94a3b8'}},y:{ticks:{color:'#94a3b8'}}}}});
}
const c1=liveChart('chSpindle','Spindle Speed (RPM)','#38bdf8');
const c2=liveChart('chTemp','Temperature (°C)','#f97316');
const c3=liveChart('chVib','Vibration (mm/s)','#22c55e');
const c4=liveChart('chPower','Power (kW)','#eab308');
let t=0;
function push(c,v){c.data.labels.push('T'+t);c.data.datasets[0].data.push(v);if(c.data.labels.length>20){c.data.labels.shift();c.data.datasets[0].data.shift();}c.update();}
async function update(){
t++;
let res=await fetch('/api/telemetry'); let d=await res.json();
push(c1,d.spindle); push(c2,d.temperature); push(c3,d.vibration); push(c4,d.power);
document.getElementById('kpiSpindle').innerText=d.spindle;
document.getElementById('kpiTemp').innerText=d.temperature;
document.getElementById('kpiHealth').innerText=d.health;
document.getElementById('kpiOee').innerText=d.oee;
}
setInterval(update,1000);
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/api/telemetry")
def telemetry():
    # LIVE DATA - Python generates new values every second
    return jsonify({
        "time": time.time(),
        "spindle": round(random.uniform(8200, 8600)),
        "temperature": round(random.uniform(62, 72), 1),
        "vibration": round(random.uniform(1.0, 2.5), 2),
        "power": round(random.uniform(3.0, 4.5), 2),
        "health": random.randint(92, 97),
        "oee": round(random.uniform(86, 88.5), 1)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
