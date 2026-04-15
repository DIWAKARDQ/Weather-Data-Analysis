from flask import Flask, jsonify, request, render_template

# Make sure to set the static and template folders directly
app = Flask(__name__, static_folder='static', static_url_path='/static')

from analyzer import WeatherAnalyzer

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/api/stats')
def get_stats():
    analyzer = WeatherAnalyzer()
    stats = analyzer.get_descriptive_stats()
    return jsonify(stats)

@app.route('/api/correlation')
def get_correlation():
    analyzer = WeatherAnalyzer()
    corr = analyzer.get_correlation_matrix()
    return jsonify(corr)

@app.route('/api/trends')
def get_trends():
    analyzer = WeatherAnalyzer()
    trends = analyzer.get_seasonal_trends()
    return jsonify(trends)

@app.route('/api/cities')
def get_cities():
    analyzer = WeatherAnalyzer()
    cities = analyzer.get_city_comparison()
    return jsonify(cities)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
