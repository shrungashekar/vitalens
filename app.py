from flask import Flask, request, jsonify, render_template
from openai import OpenAI

app = Flask(__name__)

# 🔑 Add your API key here
client = OpenAI(api_key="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")

# 🏠 Home route
@app.route('/')
def home():
    return render_template("index.html")

# 🧠 Analyze route
@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        report = data.get('report', '')

        print("RAW REPORT:", report)

        abnormal = []

        # 🔍 Split input line by line (VERY IMPORTANT)
        lines = report.split("\n")

        for line in lines:
            line = line.strip()

            # Hemoglobin
            if "Hemoglobin" in line:
                try:
                    value = float(line.split(":")[1].strip())
                    print("Hemoglobin:", value)
                    if value < 12:
                        abnormal.append("Low Hemoglobin")
                except:
                    pass

            # TSH
            if "TSH" in line:
                try:
                    value = float(line.split(":")[1].strip())
                    print("TSH:", value)
                    if value > 4:
                        abnormal.append("High TSH (Thyroid issue)")
                except:
                    pass

            # Blood Pressure
            if "Blood Pressure" in line:
                try:
                    bp = line.split(":")[1].strip()
                    systolic = int(bp.split("/")[0])
                    print("BP:", systolic)
                    if systolic > 130:
                        abnormal.append("High Blood Pressure")
                except:
                    pass

        print("ABNORMAL:", abnormal)

        # ✅ No abnormal
        if not abnormal:
            result = """Abnormal Values: None

Risk Level: Low

Urgency: Low

Next Steps:
Maintain healthy lifestyle."""
        
        # 🤖 With abnormal
        else:
            result = f"""Abnormal Values:
{', '.join(abnormal)}

Risk Level: High

Urgency: Moderate

Next Steps:
Consult a doctor and take proper care.
"""

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)})

# ▶️ Run server
if __name__ == "__main__":
    print("Starting Flask...")
    app.run(debug=True)