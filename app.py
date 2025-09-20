from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "Backend running successfully"
    })

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    dream = data.get("dream", "").strip()

    if not dream:
        return jsonify({"plan": "⚠️ No dream provided."})

    # Simple rule-based AI logic
    response = []

    # 1. General structure
    response.append(f"🎯 Your dream: \"{dream}\"")

    # 2. Category detection
    if any(word in dream.lower() for word in ["learn", "study", "course", "school", "university", "education"]):
        response.append("📚 Suggested resources: online courses (Coursera, Udemy, freeCodeCamp), YouTube tutorials, study groups.")
        response.append("🗓 Make a learning schedule and stick to it.")
        response.append("✅ Start small: complete one lesson or chapter today.")
    
    elif any(word in dream.lower() for word in ["business", "startup", "money", "company", "shop", "market"]):
        response.append("💡 Business Plan: identify what problem you are solving.")
        response.append("💰 Research startup costs and possible investors/funding.")
        response.append("📈 Start small with an MVP (minimum viable product).")
        response.append("🤝 Network with potential partners/customers.")

    elif any(word in dream.lower() for word in ["ai", "app", "software", "website", "program", "build"]):
        response.append("👨‍💻 Tools needed: Python, JavaScript, frameworks (Flask/Django/React).")
        response.append("🛠 Break project into modules (frontend, backend, database).")
        response.append("🌐 Join developer communities (GitHub, StackOverflow, Discord groups).")
        response.append("🚀 Start coding a small prototype today.")

    else:
        response.append("📝 Break it into small achievable steps.")
        response.append("🔍 Research people who already achieved this dream.")
        response.append("📆 Create a timeline with deadlines.")
        response.append("🔥 Take the first action step immediately!")

    # Return final plan
    return jsonify({"plan": "\n".join(response)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5502, debug=True)
