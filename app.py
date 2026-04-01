from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Récupération des données du formulaire
    nom = request.form['nom']
    revenu = float(request.form['revenu'])
    montant = float(request.form['montant'])

    # Logique de prédiction simple
    ratio = montant / revenu

    if ratio < 3:
        resultat = "✅ Crédit Accordé"
        couleur = "green"
    elif ratio < 5:
        resultat = "⚠️ Crédit Sous Conditions"
        couleur = "orange"
    else:
        resultat = "❌ Crédit Refusé"
        couleur = "red"

    return render_template('index.html', 
                         nom=nom,
                         resultat=resultat, 
                         couleur=couleur)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)