from flask import Flask, jsonify, request
import json

app = Flask(__name__)
# Load initial data from JSON file
with open("data.json", "r", encoding="utf-8") as f:
    jokes = json.load(f)
  
# Helper function to get new ID    
def get_new_id():
    if not jokes:
        return 1
    return max(j["id"] for j in jokes) + 1   

# Get all dad jokes (because who doesn't love a good dad joke?)
@app.route("/jokes", methods=["GET"])
def get_jokes():
    return jsonify(jokes)
  
# Get with ID
@app.route("/jokes/<int:joke_id>", methods=["GET"])
def get_joke(joke_id):
    joke = next((j for j in jokes if j["id"] == joke_id), None)
    if joke:
        return jsonify(joke)
    return jsonify({"error": "No dad joke found"}), 404

# Create new dad joke (because you can never have enough)
@app.route("/jokes", methods=["POST"])
def add_joke():
    new_joke = request.json
    new_joke["id"] = get_new_id()
    jokes.append(new_joke)
    return jsonify(new_joke), 201

# Update dad joke (to make it even more dad)
@app.route("/jokes/<int:joke_id>", methods=["PUT"])
def update_joke(joke_id):
    joke = next((j for j in jokes if j["id"] == joke_id), None)
    if joke:
        joke.update(request.json)
        return jsonify(joke)
    return jsonify({"error": "Not found"}), 404

# Delete dad joke (it was just too cringe)
@app.route("/jokes/<int:joke_id>", methods=["DELETE"])
def delete_joke(joke_id):
    global jokes
    jokes = [j for j in jokes if j["id"] != joke_id]
    return jsonify({"message": "Deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
