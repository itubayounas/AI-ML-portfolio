// ===== Edit your contact details here =====
const CONFIG = {
  email: "tubayounas205@gmail.com",
  linkedin: "https://www.linkedin.com/in/tuba-younas/",
  phone: "+92 325 1195199",
};

const SKILLS = [
  { icon: "LLM", title: "LLMs & generative AI", items: ["LLM API integration", "Groq API", "Llama 4", "Google Gemini 2.5 Flash", "Prompt engineering", "Document text extraction (PDF, DOCX)", "AI chat assistants"] },
  { icon: "AGT", title: "AI agents & automation", items: ["AI agents (n8n AI Agent)", "Agent memory", "Structured output parsing", "Tool routing", "n8n workflow automation", "Webhooks", "API orchestration"] },
  { icon: "API", title: "APIs & backend", items: ["REST API design", "Node.js", "Express.js", "Model serving behind APIs", "MongoDB CRUD", "JSON"] },
  { icon: "ML", title: "Machine learning", items: ["Supervised learning", "Classification", "Logistic Regression", "Random Forest", "Clustering (K-Means, DBSCAN)", "Class imbalance handling", "Model evaluation", "ROC AUC, precision, recall, F1", "Explainable AI (SHAP)"] },
  { icon: "DL", title: "Deep learning & computer vision", items: ["TensorFlow", "Keras", "CNNs", "Transfer learning", "Fine-tuning", "MobileNetV2", "Image preprocessing", "Data augmentation"] },
  { icon: "DS", title: "Data science", items: ["Python", "Pandas", "NumPy", "scikit-learn", "Feature engineering", "One-hot & label encoding", "Feature scaling", "Matplotlib", "Seaborn", "Jupyter", "Google Colab"] },
  { icon: "OPS", title: "Deployment & MLOps basics", items: ["Streamlit", "Streamlit Community Cloud", "Model serialization (joblib, .keras)", "REST APIs", "Git", "GitHub", "Virtual environments"] },
  { icon: "SW", title: "Full-stack engineering", items: ["Python", "JavaScript", "React", "MongoDB (MERN)", "JWT authentication", "React Native", "Flutter", "Firebase", "Tailwind CSS", "Vercel"] },
  { icon: "NXT", title: "Currently learning", items: ["RAG pipelines", "Embeddings", "Vector databases", "FastAPI"] },
];

const ROLES = ["LLM-powered apps", "AI agents", "AI automation workflows", "full-stack ML products", "computer vision models", "explainable AI"];

const LAND = [
  { name: "Forest", colors: ["#1f5c2e", "#2d7a3e", "#18492a"] },
  { name: "SeaLake", colors: ["#1b4f72", "#21618c", "#154360"] },
  { name: "AnnualCrop", colors: ["#b7a35a", "#8fa04a", "#c9b46b"] },
  { name: "Residential", colors: ["#9a8f86", "#b5aba1", "#7d736b"] },
  { name: "River", colors: ["#2e6f78", "#5b8c5a", "#3e7f6f"] },
  { name: "Pasture", colors: ["#7fae5a", "#93bf6b", "#6c9b4c"] },
  { name: "Highway", colors: ["#6b6f6a", "#8c8f84", "#55704f"] },
  { name: "Industrial", colors: ["#8a8d91", "#a3a6a8", "#6f7377"] },
];

{
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.documentElement.classList.remove("no-js");

  // Year

  // Logo scrolls back to the top (the sticky header can't be a scroll target)
  document.querySelectorAll('a[href="#top"]').forEach((a) =>
    a.addEventListener("click", (e) => {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
      history.replaceState(null, "", location.pathname + location.search);
    })
  );

  // Contact details
  const emailBtn = document.getElementById("emailBtn");
  const line = document.getElementById("contactLine");
  const parts = [];
  if (CONFIG.email) {
    emailBtn.href = "mailto:" + CONFIG.email;
    emailBtn.removeAttribute("target");
    emailBtn.textContent = "Email me";
    parts.push(CONFIG.email);
  }
  if (CONFIG.phone) parts.push(CONFIG.phone);
  if (CONFIG.linkedin) {
    const a = document.createElement("a");
    a.href = CONFIG.linkedin; a.target = "_blank"; a.rel = "noopener";
    a.className = "btn outline-light"; a.textContent = "LinkedIn";
    emailBtn.parentElement.appendChild(a);
  }
  line.textContent = parts.join("  ·  ");

  // Mobile menu
  const menuBtn = document.getElementById("menuBtn");
  const navLinks = document.getElementById("navLinks");
  menuBtn.addEventListener("click", () => {
    const open = navLinks.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", String(open));
  });
  navLinks.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => {
    navLinks.classList.remove("open");
    menuBtn.setAttribute("aria-expanded", "false");
  }));

  // Certificate lightbox
  const lb = document.getElementById("lightbox");
  const lbImg = document.getElementById("lbImg");
  const closeLb = () => { lb.hidden = true; lbImg.src = ""; };
  document.querySelectorAll(".cert").forEach((b) => b.addEventListener("click", () => {
    lbImg.src = b.dataset.src; lbImg.alt = b.dataset.alt; lb.hidden = false;
    document.getElementById("lbClose").focus();
  }));
  document.getElementById("lbClose").addEventListener("click", closeLb);
  lb.addEventListener("click", (e) => { if (e.target === lb) closeLb(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !lb.hidden) closeLb(); });

  // Skills
  const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  document.getElementById("skillGrid").innerHTML = SKILLS.map((g) => `
    <div class="skill reveal">
      <h3><i>${esc(g.icon)}</i>${esc(g.title)}</h3>
      <ul>${g.items.map((s) => `<li>${esc(s)}</li>`).join("")}</ul>
    </div>`).join("");

  // Reveal on scroll
  const revealObs = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("in"); revealObs.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach((el) => {
    if (reduce) el.classList.add("in"); else revealObs.observe(el);
  });

  // Typing effect
  const typed = document.getElementById("typed");
  if (!reduce) {
    let r = 0, i = ROLES[0].length, deleting = true;
    const tick = () => {
      const word = ROLES[r];
      i += deleting ? -1 : 1;
      typed.textContent = word.slice(0, i);
      let wait = deleting ? 40 : 75;
      if (!deleting && i === word.length) { deleting = true; wait = 1800; }
      else if (deleting && i === 0) { deleting = false; r = (r + 1) % ROLES.length; wait = 300; }
      setTimeout(tick, wait);
    };
    setTimeout(tick, 2200);
  }

  // Counters
  const countObs = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target, end = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), suf = el.dataset.suffix || "";
      const t0 = performance.now(), dur = 1400;
      const step = (t) => {
        const p = Math.min(1, (t - t0) / dur), v = end * (1 - Math.pow(1 - p, 3));
        el.textContent = v.toFixed(dec) + suf;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
      countObs.unobserve(el);
    });
  }, { threshold: 0.6 });
  if (!reduce) document.querySelectorAll("[data-count]").forEach((el) => countObs.observe(el));

  // EuroSAT tile mosaic
  const tiles = document.getElementById("tiles");
  const label = document.getElementById("tileLabel");
  const conf = document.getElementById("tileConf");
  if (tiles) for (let k = 0; k < 48; k++) tiles.appendChild(document.createElement("i"));
  let li = 0;
  const paint = () => {
    if (!tiles) return;
    const land = LAND[li % LAND.length];
    tiles.querySelectorAll("i").forEach((t) => {
      t.style.background = land.colors[Math.floor(Math.random() * land.colors.length)];
    });
    label.textContent = land.name;
    conf.textContent = (88 + Math.random() * 11).toFixed(1) + "%";
    li++;
  };
  paint();
  if (!reduce && tiles) setInterval(paint, 3200);

  // Stress level cycle
  const levels = document.querySelectorAll(".lv");
  let lvl = 1;
  if (!reduce && levels.length) setInterval(() => {
    levels.forEach((l) => l.classList.remove("on"));
    lvl = (lvl + 1) % levels.length;
    levels[lvl].classList.add("on");
  }, 2000);

  // Hero neural network
  const canvas = document.getElementById("net");
  const ctx = canvas.getContext("2d");
  const LAYERS = [4, 6, 6, 3];
  let nodes = [], edges = [], pulses = [], W = 0, H = 0;
  const build = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    nodes = []; edges = [];
    const padX = W / (LAYERS.length * 2), top = 20, bottom = H - 44;
    LAYERS.forEach((n, l) => {
      const x = padX + l * (W - 2 * padX) / (LAYERS.length - 1);
      for (let j = 0; j < n; j++) {
        const y = top + (j + 0.5) * (bottom - top) / n;
        nodes.push({ x, y, l, glow: 0 });
      }
    });
    nodes.forEach((a) => nodes.forEach((b) => { if (b.l === a.l + 1) edges.push([a, b]); }));
  };
  const spawn = () => {
    const starts = nodes.filter((n) => n.l === 0);
    let cur = starts[Math.floor(Math.random() * starts.length)];
    const path = [cur];
    while (cur.l < LAYERS.length - 1) {
      const next = nodes.filter((n) => n.l === cur.l + 1);
      cur = next[Math.floor(Math.random() * next.length)];
      path.push(cur);
    }
    pulses.push({ path, t: 0 });
  };
  const draw = () => {
    ctx.clearRect(0, 0, W, H);
    ctx.lineWidth = 1;
    ctx.strokeStyle = "rgba(230,245,200,0.13)";
    edges.forEach(([a, b]) => { ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); });
    pulses.forEach((p) => {
      p.t += 0.018;
      const seg = Math.floor(p.t), f = p.t - seg;
      if (seg >= p.path.length - 1) { p.path[p.path.length - 1].glow = 1; p.done = true; return; }
      const a = p.path[seg], b = p.path[seg + 1];
      a.glow = Math.max(a.glow, 0.8);
      ctx.strokeStyle = "rgba(255,111,89,0.7)"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(a.x + (b.x - a.x) * f, a.y + (b.y - a.y) * f); ctx.stroke();
      ctx.fillStyle = "#ff6f59";
      ctx.beginPath(); ctx.arc(a.x + (b.x - a.x) * f, a.y + (b.y - a.y) * f, 4, 0, Math.PI * 2); ctx.fill();
    });
    pulses = pulses.filter((p) => !p.done);
    nodes.forEach((n) => {
      const r = n.l === LAYERS.length - 1 ? 11 : 8;
      if (n.glow > 0.02) {
        ctx.fillStyle = `rgba(255,111,89,${0.35 * n.glow})`;
        ctx.beginPath(); ctx.arc(n.x, n.y, r + 9 * n.glow, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = n.glow > 0.3 ? "#ff6f59" : "#e6f5c8";
      ctx.beginPath(); ctx.arc(n.x, n.y, r, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = "#00463c"; ctx.lineWidth = 3; ctx.stroke();
      n.glow *= 0.96;
    });
  };
  const loop = () => {
    if (Math.random() < 0.05 && pulses.length < 7) spawn();
    draw();
    requestAnimationFrame(loop);
  };
  const netObs = new ResizeObserver(() => { build(); draw(); });
  netObs.observe(canvas);
  build();
  if (reduce) { for (let k = 0; k < 4; k++) spawn(); pulses.forEach((p) => (p.t = 1.5)); draw(); }
  else loop();
}
