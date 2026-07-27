from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

weights = {
    'T1': 0.20,
    'T2': 0.20,
    'T3': 0.30,
    'T4': 0.30,
}

total_score = 1000


@app.route('/')
def index():
    return render_template('index.html', logo='logo.png')


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    agents = data.get('agents', [])

    if not agents:
        return jsonify({'error': 'No agents provided'}), 400

    for indicator in ['T1', 'T2', 'T3', 'T4']:
        tokens_list = [a.get(indicator, 0) for a in agents if a.get(indicator, 0) > 0]
        if not tokens_list:
            return jsonify({'error': f'Missing or zero tokens for {indicator}'}), 400

    results = []
    for agent in agents:
        name = agent.get('name', 'Unknown')
        raw_scores = {}
        weighted_score = 0.0
        for indicator, weight in weights.items():
            token = agent.get(indicator, 0)
            min_token = min(a.get(indicator, 0) for a in agents if a.get(indicator, 0) > 0)
            max_score = total_score * weight
            raw = round(max_score * min_token / token, 2) if token > 0 else 0
            raw_scores[indicator] = round(raw, 2)
            weighted_score += raw

        total = round(weighted_score, 2)
        results.append({
            'name': name,
            'scores': raw_scores,
            'total': total,
        })

    results.sort(key=lambda x: x['total'], reverse=True)

    for r in results:
        total = r['total']
        if total >= 800:
            r['grade'] = 'A'
            r['grade_label'] = 'Token节省者🎉'
        elif total >= 600:
            r['grade'] = 'B'
            r['grade_label'] = 'B'
        elif total >= 400:
            r['grade'] = 'C'
            r['grade_label'] = 'C'
        else:
            r['grade'] = 'D'
            r['grade_label'] = 'Token终结者☠️'

    return jsonify({'results': results})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
