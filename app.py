import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_secret_key")

# ===============================
# Weight Definitions
# ===============================
size_weights = {'moderate': 1, 'large': 3, 'complex': 5}
risk_weights = {'low': 1, 'moderate': 2, 'high': 3}
budget_weights = {'client': 2, 'developers': 3}
stability_weights = {'stable': 3, 'evolving': 2}
client_involvement_weights = {'approachable': 3, 'not_approachable': 1}
time_complexity_weights = {'short': 1, 'medium': 2, 'long': 3}

# ===============================
# Process Model Metadata
# ===============================
process_model_info = {
    'Agile': {
        'description': "Agile is an iterative and flexible model focusing on collaboration and continuous feedback.",
        'image': "static/images/Agile.png"
    },
    'Scrum': {
        'description': "Scrum emphasizes teamwork, accountability, and incremental development.",
        'image': "static/images/Scrum.png"
    },
    'Waterfall': {
        'description': "Waterfall is a linear approach, best for well-defined projects.",
        'image': "static/images/Waterfall.png"
    },
    'XP': {
        'description': "XP improves software quality through frequent releases and collaboration.",
        'image': "static/images/XP.png"
    },
    'Spiral': {
        'description': "The Spiral model combines iterative development with risk management.",
        'image': "static/images/Spiral.png"
    },
    'Incremental': {
        'description': "Incremental development allows partial implementation in steps.",
        'image': "static/images/Incremental.png"
    }
}

# ===============================
# Routes
# ===============================
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/input', methods=['GET', 'POST'])
def input_page():
    if request.method == 'POST':
        flash("Project details submitted successfully!", "success")
        return redirect(url_for('parameters_page'))
    return render_template('input.html')


@app.route('/parameters', methods=['GET', 'POST'])
def parameters_page():
    if request.method == 'POST':
        return redirect(url_for(
            'results_page',
            size=request.form.get('size'),
            risk=request.form.get('risk'),
            budget=request.form.get('budget'),
            stability=request.form.get('stability'),
            client_involvement=request.form.get('client_involvement'),
            time_complexity=request.form.get('time_complexity')
        ))
    return render_template('parameters.html')


@app.route('/results')
def results_page():
    # ===============================
    # Get parameters
    # ===============================
    size = request.args.get('size')
    risk = request.args.get('risk')
    budget = request.args.get('budget')
    stability = request.args.get('stability')
    client_involvement = request.args.get('client_involvement')
    time_complexity = request.args.get('time_complexity')

    if not all([size, risk, budget, stability, client_involvement, time_complexity]):
        flash("Please complete all fields.", "danger")
        return redirect(url_for('parameters_page'))

    # ===============================
    # Calculate Score
    # ===============================
    score = (
        size_weights.get(size, 0) +
        risk_weights.get(risk, 0) +
        budget_weights.get(budget, 0) +
        stability_weights.get(stability, 0) +
        client_involvement_weights.get(client_involvement, 0) +
        time_complexity_weights.get(time_complexity, 0)
    )

    # ===============================
    # Score → Process Model Mapping
    # ===============================
    if score <= 8:
        process_model = "Waterfall"
    elif score <= 12:
        process_model = "Scrum"
    elif score <= 15:
        process_model = "Agile"
    elif score <= 17:
        process_model = "XP"
    elif score <= 19:
        process_model = "Spiral"
    else:
        process_model = "Incremental"

    # ===============================
    # Chart Scores (JS compatible)
    # ===============================
    process_model_scores = {
        'Agile': 70,
        'Scrum': 65,
        'Waterfall': 55,
        'XP': 68,
        'Spiral': 60,
        'Incremental': 75
    }

    # Boost recommended model
    process_model_scores[process_model] += 25

    # ===============================
    # Visualization Data (Academic)
    # ===============================
    params = {
        'size': [70, 50, 90, 60, 80],
        'budget': [80, 60, 100, 70, 85],
        'risk': [60, 75, 85, 50, 65],
        'stability': [65, 55, 95, 65, 70],
        'client_involvement': [75, 70, 50, 80, 78],
        'time_complexity': [68, 58, 88, 62, 72]
    }

    model_info = process_model_info.get(process_model)

    return render_template(
        'results.html',
        process_model=process_model,
        process_model_scores=process_model_scores,
        model_info=model_info,
        **params
    )


@app.route('/about')
def about_page():
    return render_template('about.html')


# ===============================
# App Entry
# ===============================
if __name__ == '__main__':
    app.run(debug=True)
