from flask import Flask, request, jsonify

app = Flask(__name__)

PROMPTS = {}
NEXT_ID = 1


#TÜM PROMPTLARI LİSTELE
@app.get("/api/prompts")
def list_prompts():
    category = request.args.get("category")

    if category:
        prompts = [
            prompt for prompt in PROMPTS.values()
            if prompt["category"].lower() == category.strip().lower()
        ]
        return jsonify(prompts), 200

    return jsonify(list(PROMPTS.values())), 200


#PROMPT EKLE
@app.post("/api/prompts")
def create_prompt():
    global NEXT_ID
    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    description = (data.get("description") or "").strip()
    prompt_text = (data.get("prompt_text") or "").strip()
    category = (data.get("category") or "").strip()

    if not title:
        return jsonify({"error": "title boş olamaz"}), 400

    if not prompt_text:
        return jsonify({"error": "prompt text boş olamaz"}), 400
    
    if not category:
        return jsonify({"error": "category boş olamaz"}), 400

    prompt = {
        "id": NEXT_ID,
        "title": title,
        "description": description,
        "prompt_text": prompt_text,
        "category": category,
        "usage_count": 0
    }

    PROMPTS[NEXT_ID] = prompt
    NEXT_ID += 1

    return jsonify(prompt), 201


#TEK PROMPT GÖRÜNTÜLE
@app.get("/api/prompts/<int:prompt_id>")
def get_prompt(prompt_id):
    prompt = PROMPTS.get(prompt_id)
    if not prompt:
        return jsonify({"error": "prompt bulunamadı"}),404
    return jsonify(prompt),200

#PROMPT KULLAN
@app.get("/api/prompts/<int:prompt_id>/use")
def use_prompt(prompt_id):
    prompt = PROMPTS.get(prompt_id)
    if not prompt:
        return jsonify({"error": "prompt bulunamadı"}), 404
    prompt["usage_count"] += 1
    return jsonify({"title": prompt["title"], "usage_count": prompt["usage_count"]}), 200


# EN ÇOK KULLANILAN PROMPTLARI LİSTELE
@app.get("/api/prompts/popular")
def popular_prompts():
    prompts = sorted(
        PROMPTS.values(),
        key=lambda prompt: prompt["usage_count"],
        reverse=True
    )

    return jsonify(prompts), 200

if __name__ == "__main__":
    app.run(debug = True)
