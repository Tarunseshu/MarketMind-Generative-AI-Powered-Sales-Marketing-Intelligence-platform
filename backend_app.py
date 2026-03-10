"""
MarketMind: Generative AI-Powered Sales & Marketing Intelligence Platform
Backend API — Python Flask

Run with:
    pip install flask flask-cors openai
    python backend_app.py

Endpoints:
    POST /api/analyze        — Analyze market/product with AI
    POST /api/leads          — Score and enrich a lead
    POST /api/campaign       — Generate a campaign strategy
    POST /api/competitive    — Competitive intelligence report
    GET  /api/dashboard      — Dashboard KPI metrics
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import datetime

# ─────────────────────────────────────────────
# If using OpenAI, uncomment and set your key:
# import openai
# openai.api_key = "YOUR_OPENAI_API_KEY"
# ─────────────────────────────────────────────

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from the frontend

# ─── Simulated AI Response Generators ────────────────────────────────────────
# In production, replace these with real LLM calls (OpenAI, Anthropic, etc.)

def ai_market_analysis(product: str, industry: str, target: str) -> dict:
    """
    Production: Call OpenAI/Anthropic API here.
    Example (OpenAI):
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": f"Analyze {product} in {industry} for {target}"}]
        )
        return {"analysis": response.choices[0].message.content}
    """
    return {
        "summary": f"The {industry} market for {product} targeting {target} shows significant growth potential "
                   f"with an estimated CAGR of {random.randint(12, 28)}% over the next 5 years.",
        "opportunities": [
            f"Untapped segment in mid-market {target} companies",
            "Rising demand driven by digital transformation initiatives",
            f"Competitor gaps in {industry} personalization and automation",
        ],
        "risks": [
            "Increasing regulatory pressure on data privacy",
            "Economic headwinds affecting enterprise spend",
            "Commoditization risk in core feature set",
        ],
        "sentiment_score": round(random.uniform(0.62, 0.91), 2),
        "market_size_usd_bn": round(random.uniform(4.2, 18.7), 1),
        "trend_keywords": ["AI automation", "personalization", "omnichannel", "revenue intelligence"],
    }


def ai_lead_scoring(name: str, company: str, role: str, industry: str) -> dict:
    score = random.randint(55, 98)
    tier = "Hot" if score >= 80 else "Warm" if score >= 65 else "Cold"
    return {
        "lead_name": name,
        "company": company,
        "role": role,
        "industry": industry,
        "score": score,
        "tier": tier,
        "fit_reasons": [
            f"{company} matches ICP for enterprise segment",
            f"{role} is a key decision-maker in the buying journey",
            "Recent funding round signals budget availability",
        ],
        "recommended_action": "Schedule executive demo within 48 hours" if tier == "Hot"
                              else "Send personalized nurture sequence" if tier == "Warm"
                              else "Add to long-term drip campaign",
        "predicted_close_probability": f"{score - random.randint(2, 10)}%",
        "next_best_channel": random.choice(["LinkedIn outreach", "Email sequence", "Cold call", "Webinar invite"]),
    }


def ai_campaign_strategy(goal: str, budget: int, audience: str, channels: list) -> dict:
    per_channel = budget // max(len(channels), 1)
    return {
        "campaign_name": f"MarketMind_{goal.replace(' ', '_')}_Q{random.randint(1, 4)}",
        "goal": goal,
        "total_budget_usd": budget,
        "audience": audience,
        "duration_weeks": random.randint(4, 12),
        "channels": [
            {
                "name": ch,
                "budget_usd": per_channel,
                "expected_reach": random.randint(5000, 80000),
                "expected_conversions": random.randint(30, 500),
                "primary_message": f"AI-powered insights to transform your {audience} strategy",
            }
            for ch in channels
        ],
        "content_themes": [
            "ROI-focused case studies",
            "Interactive product demos",
            "Thought leadership whitepapers",
            "Personalized video outreach",
        ],
        "estimated_pipeline_usd": budget * random.randint(8, 22),
        "projected_roi": f"{random.randint(240, 680)}%",
    }


def ai_competitive_intel(competitor: str, your_product: str) -> dict:
    return {
        "competitor": competitor,
        "your_product": your_product,
        "analysis_date": datetime.date.today().isoformat(),
        "competitor_strengths": [
            "Strong brand recognition in enterprise market",
            "Mature ecosystem with 300+ integrations",
            "Significant sales team and geographic coverage",
        ],
        "competitor_weaknesses": [
            "Slow product innovation cycle (18-month release cadence)",
            "High pricing tier alienates SMB segment",
            "Poor AI/ML capabilities in core product",
            "Low NPS score (34) per recent G2 reviews",
        ],
        "your_advantages": [
            f"{your_product} leverages real-time generative AI for instant insights",
            "10x faster time-to-value — setup in hours, not months",
            "Transparent pricing with no hidden professional services fees",
            "Superior UX rated #1 in usability on Capterra",
        ],
        "battlecard_summary": f"Against {competitor}, lead with speed, AI depth, and TCO. "
                              f"Avoid feature-for-feature comparisons on legacy integrations.",
        "win_rate_estimate": f"{random.randint(42, 71)}%",
    }


def get_dashboard_metrics() -> dict:
    return {
        "pipeline_value_usd": random.randint(2_400_000, 8_900_000),
        "leads_this_month": random.randint(340, 1200),
        "avg_lead_score": round(random.uniform(68.2, 84.7), 1),
        "campaigns_active": random.randint(5, 18),
        "ai_insights_generated": random.randint(1200, 9800),
        "win_rate_pct": round(random.uniform(31.0, 58.0), 1),
        "revenue_influenced_usd": random.randint(800_000, 4_200_000),
        "churn_risk_accounts": random.randint(3, 22),
        "top_channels": [
            {"name": "Email", "conversion_pct": round(random.uniform(3.2, 8.1), 1)},
            {"name": "LinkedIn", "conversion_pct": round(random.uniform(2.1, 6.4), 1)},
            {"name": "Webinar", "conversion_pct": round(random.uniform(5.0, 12.3), 1)},
            {"name": "Cold Call", "conversion_pct": round(random.uniform(1.1, 4.2), 1)},
        ],
        "monthly_trend": [
            {"month": "Oct", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
            {"month": "Nov", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
            {"month": "Dec", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
            {"month": "Jan", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
            {"month": "Feb", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
            {"month": "Mar", "leads": random.randint(200, 700), "won": random.randint(20, 80)},
        ],
    }


# ─── API Routes ───────────────────────────────────────────────────────────────

@app.route("/api/dashboard", methods=["GET"])
def dashboard():
    return jsonify({"status": "ok", "data": get_dashboard_metrics()})


@app.route("/api/analyze", methods=["POST"])
def analyze():
    body = request.get_json(force=True)
    product  = body.get("product", "SaaS Platform")
    industry = body.get("industry", "Technology")
    target   = body.get("target", "Enterprise")
    result = ai_market_analysis(product, industry, target)
    return jsonify({"status": "ok", "data": result})


@app.route("/api/leads", methods=["POST"])
def leads():
    body = request.get_json(force=True)
    result = ai_lead_scoring(
        name     = body.get("name", "Unknown"),
        company  = body.get("company", "ACME Corp"),
        role     = body.get("role", "Manager"),
        industry = body.get("industry", "Technology"),
    )
    return jsonify({"status": "ok", "data": result})


@app.route("/api/campaign", methods=["POST"])
def campaign():
    body = request.get_json(force=True)
    result = ai_campaign_strategy(
        goal     = body.get("goal", "Lead Generation"),
        budget   = int(body.get("budget", 50000)),
        audience = body.get("audience", "SMB Decision Makers"),
        channels = body.get("channels", ["Email", "LinkedIn"]),
    )
    return jsonify({"status": "ok", "data": result})


@app.route("/api/competitive", methods=["POST"])
def competitive():
    body = request.get_json(force=True)
    result = ai_competitive_intel(
        competitor   = body.get("competitor", "CompetitorX"),
        your_product = body.get("your_product", "MarketMind"),
    )
    return jsonify({"status": "ok", "data": result})


# ─── Entrypoint ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("🚀 MarketMind Backend API running at http://localhost:5000")
    app.run(debug=True, port=5000)
