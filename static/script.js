// ── Substitution data ──────────────────────────────────────────────
const PRESET_SUBS = {
    dairy: [
        { from: "milk",    to: "almond milk" },
        { from: "cream",   to: "oat cream" },
        { from: "butter",  to: "vegan butter" },
        { from: "cheese",  to: "vegan cheese" },
        { from: "yogurt",  to: "coconut yogurt" },
    ],
    nuts: [
        { from: "peanut butter", to: "sunflower seed butter" },
        { from: "almonds",       to: "pumpkin seeds" },
        { from: "cashews",       to: "sunflower seeds" },
        { from: "walnuts",       to: "hemp seeds" },
        { from: "pine nuts",     to: "toasted breadcrumbs" },
    ]
};

let customSubs = [];   // user-added substitutions

function updateSubPanel() {
    const allergy = document.getElementById("allergy").value;
    const panel   = document.getElementById("sub-panel");

    if (!allergy) {
        panel.classList.remove("visible");
        return;
    }

    panel.classList.add("visible");
    renderChips(allergy);
}

function renderChips(allergy) {
    const chips = document.getElementById("sub-chips");
    const presets = PRESET_SUBS[allergy] || [];
    const all = [...presets, ...customSubs];

    chips.innerHTML = all.map(s =>
        `<div class="sub-chip">
            <span>${s.from}</span>
            <span class="arrow">→</span>
            <span>${s.to}</span>
        </div>`
    ).join("");
}

function addCustomSub() {
    const fromEl = document.getElementById("sub-from");
    const toEl   = document.getElementById("sub-to");
    const from   = fromEl.value.trim();
    const to     = toEl.value.trim();

    if (!from || !to) return;

    customSubs.push({ from, to });
    fromEl.value = "";
    toEl.value   = "";

    const allergy = document.getElementById("allergy").value;
    if (allergy) renderChips(allergy);
}

function getActiveSubs() {
    const allergy = document.getElementById("allergy").value;
    return [...(PRESET_SUBS[allergy] || []), ...customSubs];
}

// ── Recommendations ────────────────────────────────────────────────
async function getRecommendations() {
    const btn     = document.getElementById("recommend-btn");
    const loading = document.getElementById("loading");
    const section = document.getElementById("results-section");

    const diet    = document.getElementById("diet").value;
    const allergy = document.getElementById("allergy").value;
    const calories = document.getElementById("calories").value;
    const cuisine = document.getElementById("cuisine").value;

    btn.disabled = true;
    loading.style.display = "block";
    section.innerHTML = "";

    try {
        const response = await fetch("/recommend", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ diet, allergy, calories, cuisine })
        });

        const data = await response.json();
        loading.style.display = "none";
        btn.disabled = false;

        if (!data.length) {
            section.innerHTML = `
                <div class="empty-state">
                    <div class="icon">🍽️</div>
                    <p>No meals matched your filters.<br>Try adjusting your preferences.</p>
                </div>`;
            return;
        }

        const subs  = getActiveSubs();
        const subHtml = subs.length
            ? `<div class="sub-tips">
                <div class="sub-tips-label">Swap these ingredients</div>
                <div class="sub-tips-list">
                    ${subs.map((s, i) =>
                        `<span class="sub-tip-item">${i > 0 ? " &nbsp;·&nbsp; " : ""}<span>${s.from}</span> → <span>${s.to}</span></span>`
                    ).join("")}
                </div>
               </div>`
            : "";

        section.innerHTML = `
            <p class="results-heading">${data.length} meal${data.length !== 1 ? "s" : ""} for you</p>
            <div class="results-grid">
                ${data.map(item => `
                    <div class="recipe-card">
                        <div class="card-top">
                            <h3>${item.name}</h3>
                            <div class="badges">
                                <span class="badge badge-cuisine">${item.cuisine}</span>
                                <span class="badge badge-cal">${item.calories} kcal</span>
                            </div>
                        </div>
                        <p class="recipe-text">${item.recipe}</p>
                        ${subHtml}
                    </div>`).join("")}
            </div>`;
    } catch (err) {
        loading.style.display = "none";
        btn.disabled = false;
        section.innerHTML = `
            <div class="empty-state">
                <div class="icon">⚠️</div>
                <p>Something went wrong. Please try again.</p>
            </div>`;
    }
}

// ── Tab switching ──────────────────────────────────────────────────
function switchTab(tab, btn) {
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));

    document.getElementById(`tab-${tab}`).classList.add("active");
    btn.classList.add("active");

    if (tab === "insights") loadAnalytics();
}

// ── Analytics ──────────────────────────────────────────────────────
async function loadAnalytics() {
    const container = document.getElementById("analytics-content");
    container.innerHTML = `<div class="insights-loading"><div class="spinner"></div>Loading insights…</div>`;

    try {
        const res  = await fetch("/analytics");
        const data = await res.json();
        renderAnalytics(data);
    } catch {
        container.innerHTML = `<div class="empty-state"><div class="icon">⚠️</div><p>Could not load insights.</p></div>`;
    }
}

function renderAnalytics(data) {
    const container = document.getElementById("analytics-content");
    const { top_meals, top_cuisines, top_filters, total_searches } = data;

    const maxMeals    = top_meals[0]?.count    || 1;
    const maxCuisines = top_cuisines[0]?.count || 1;
    const maxFilters  = top_filters[0]?.count  || 1;

    const noDataHtml = `<div class="no-data"><div class="icon">📭</div><p>No data yet — start searching!</p></div>`;

    const filterTypeLabels = { diet: "Diet", allergy: "Allergy", calories: "Calories" };
    const filterTypeEmoji  = { diet: "🥗", allergy: "⚠️", calories: "🔥" };

    container.innerHTML = `
        <div class="stat-pill">🔍 ${total_searches} searches logged</div>

        <div class="insights-grid" style="margin-top: 20px;">
            <div class="insight-card wide">
                <h3>🏆 Most Recommended Meals</h3>
                ${top_meals.length ? top_meals.map(m => `
                    <div class="bar-row">
                        <span class="bar-label">${m.name}</span>
                        <div class="bar-track"><div class="bar-fill" style="width:${Math.round(m.count/maxMeals*100)}%"></div></div>
                        <span class="bar-count">${m.count}</span>
                    </div>`).join("") : noDataHtml}
            </div>

            <div class="insight-card">
                <h3>🌍 Popular Cuisines</h3>
                ${top_cuisines.length ? top_cuisines.map(c => `
                    <div class="bar-row">
                        <span class="bar-label">${c.name}</span>
                        <div class="bar-track"><div class="bar-fill" style="width:${Math.round(c.count/maxCuisines*100)}%"></div></div>
                        <span class="bar-count">${c.count}</span>
                    </div>`).join("") : noDataHtml}
            </div>

            <div class="insight-card">
                <h3>🎛 Most Selected Filters</h3>
                ${top_filters.length
                    ? `<div style="display:flex;flex-wrap:wrap;gap:4px;margin-bottom:16px;">
                        ${top_filters.map(f => `
                            <span class="filter-tag">
                                ${filterTypeEmoji[f.type] || ""} ${f.value}
                                <span class="ft-type">${filterTypeLabels[f.type] || f.type}</span>
                                <span style="color:var(--muted)">· ${f.count}</span>
                            </span>`).join("")}
                       </div>
                       <div>
                        ${top_filters.map(f => `
                            <div class="bar-row">
                                <span class="bar-label">${f.value}</span>
                                <div class="bar-track"><div class="bar-fill" style="width:${Math.round(f.count/maxFilters*100)}%"></div></div>
                                <span class="bar-count">${f.count}</span>
                            </div>`).join("")}
                       </div>`
                    : noDataHtml}
            </div>
        </div>`;
}
