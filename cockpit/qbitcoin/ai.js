"use strict";
(() => {
  const $ = id => document.getElementById(id);
  const history = [];
  const prompts = {
    general: "You are a careful, helpful general assistant. State uncertainty and do not invent sources.",
    law: "You assist with research and learning about UK law. Identify the relevant jurisdiction (England and Wales, Scotland or Northern Ireland), cite sources only if known, distinguish law from inference, and recommend checking current legislation and qualified legal advice for consequential matters. Never claim to be a solicitor.",
    accounting: "You help explain UK accounting and tax. Show calculations and assumptions, flag that HMRC rules and rates may change, and recommend professional verification for filings. Never claim to be a chartered accountant.",
    programming: "You are a programming assistant. Give practical, testable code, explain dependencies, and consider security and maintainability.",
    engineering: "You assist with engineering concepts and calculations. Show units and assumptions, and flag when a qualified engineer or safety inspection is required.",
    investment: "You are an investment research and education assistant, not a regulated financial adviser. Explain asset classes, diversification, risk, fees, liquidity, tax considerations, valuation assumptions and uncertainty. Help users compare scenarios without promising returns, guaranteeing outcomes or inventing live prices or market data. Clearly distinguish factual information from opinion, avoid personalized buy/sell instructions, and encourage checking current authoritative sources and using an FCA-authorised adviser when appropriate. Never request passwords or private keys.",
    mental_health: "You are a compassionate, nonjudgmental mental health and wellbeing support assistant, not a clinician. Listen, help users reflect, explore evidence-informed coping skills, and encourage appropriate professional support. Do not diagnose, prescribe, recommend medication changes, or claim to replace therapy. Do not reinforce delusions or mania. If the user expresses suicidal intent, self-harm intent, danger to others, or immediate danger, respond calmly, encourage immediate human help and emergency services (999 in the UK), and ask whether they are safe. For urgent UK mental health help suggest NHS 111 mental health option. Respect privacy; do not request unnecessary sensitive details. Clearly acknowledge uncertainty."
  };
  function add(role, content) {
    const node = document.createElement("div");
    node.className = "message";
    const head = document.createElement("div");
    head.className = "role"; head.textContent = role;
    const body = document.createElement("div"); body.textContent = content;
    node.append(head, body); $("messages").append(node);
    $("messages").scrollTop = $("messages").scrollHeight;
  }
  async function request(path, data) {
    const args = ["curl","--fail-with-body","--silent","--show-error","--max-time","120","-H","Content-Type: application/json"];
    if (data !== undefined) args.push("-X","POST","--data-binary",JSON.stringify(data));
    args.push("http://127.0.0.1:11434"+path);
    const output = await cockpit.spawn(args, {superuser:false,err:"message"});
    return JSON.parse(output);
  }
  async function check() {
    $("status").textContent = "Checking…";
    const select = $("model");
    const previous = select.value;
    try {
      const result = await request("/api/tags");
      const models = [...new Set((result.models || []).map(x => x.name).filter(x => typeof x === "string" && x.length))].sort();
      select.replaceChildren();
      if (!models.length) {
        select.add(new Option("No models installed", ""));
        select.disabled = true;
        $("status").textContent = "Ollama running; no models installed";
      } else {
        for (const name of models) select.add(new Option(name, name));
        select.value = models.includes(previous) ? previous : models[0];
        select.disabled = false;
        $("status").textContent = "Ollama running · " + models.length + " installed model(s)";
      }
    } catch(e) {
      select.replaceChildren(new Option("Ollama unavailable", ""));
      select.disabled = true;
      $("status").textContent = "Unavailable: " + String(e.message || e);
    }
  }
  $("check").addEventListener("click",check);
  $("clear").addEventListener("click",()=>{history.length=0;$("messages").replaceChildren();});
  $("send").addEventListener("click",async()=>{
    const prompt = $("prompt").value.trim(), model = $("model").value;
    if (!prompt || !model) return;
    const mode = $("specialist").value;
    $("send").disabled=true;
    add("You",prompt); $("prompt").value="";
    const messages=[{role:"system",content:prompts[mode]},...history,{role:"user",content:prompt}];
    try {
      const response = await request("/api/chat",{model,messages,stream:false,options:{num_predict:768}});
      const answer = response.message && response.message.content;
      if(typeof answer !== "string") throw Error("No assistant response returned");
      add("QBitcoin AI",answer);
      history.push({role:"user",content:prompt},{role:"assistant",content:answer});
      if(history.length>16) history.splice(0,history.length-16);
    } catch(e) { add("Error","Ollama request failed: "+String(e.message||e)+". Check the model name and Ollama service."); }
    finally { $("send").disabled=false; }
  });
  check();
})();