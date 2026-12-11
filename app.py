from flask import Flask, request, jsonify, render_template
from tensorflow.keras.models import load_model
import numpy as np
import json

app = Flask(__name__)



model = load_model("performance_model.keras")

with open("performance_classes.json", "r") as f:
    categories = json.load(f)

print("Loaded Categories:", categories)

#Home Page
@app.route("/")
def home():
    return render_template('Student_performance_predictor.html')


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        features = [
            data["attendance_pct"],
            data["study_hours_per_week"],
            data["previous_score"],
            data["assignment_completion_pct"],
            data["internal_assessment_score"],
            data["participation_score"]
        ]

        input_data = np.array([features], dtype=np.float32)

        prediction = model.predict(input_data, verbose=0)

        predicted_class = int(np.argmax(prediction[0]))

        result = categories[predicted_class]

        print("Raw Prediction:", prediction)
        print("Predicted Category:", result)

        return jsonify({
                    "prediction": result,
                    "probabilities": prediction[0].tolist()
                })

    except Exception as e:
        print("Prediction Error:", str(e))

        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    print("Starting Flask Server...")
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
