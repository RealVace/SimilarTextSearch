import os
import pandas as pd
from flask import Flask, request, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'Text.xlsx')

def load_data():
    try:
        df = pd.read_excel(DATA_FILE)
        
        if 'text' not in df.columns:
            return None, "Klaida: Excel faile nerastas stulpelis 'text'."
            
        documents = df['text'].dropna().tolist()
        return documents, None
    except FileNotFoundError:
        return None, f"Klaida: Failas '{DATA_FILE}' nerastas."
    except Exception as e:
        return None, f"Klaida nuskaitant failą: {e}"

documents, error_msg = load_data()

vectorizer = TfidfVectorizer()
tfidf_matrix = None

if documents:
    tfidf_matrix = vectorizer.fit_transform(documents)

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    search_query = ""
    
    if request.method == 'POST':
        search_query = request.form.get('query')
        
        if search_query and documents and tfidf_matrix is not None:
            query_vec = vectorizer.transform([search_query])
            
            similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
            
            related_docs_indices = similarities.argsort()[::-1]
            
            for i in related_docs_indices[:5]:
                if similarities[i] > 0:
                    results.append({
                        'text': documents[i],
                        'score': round(similarities[i], 4)
                    })

    return render_template('index.html', results=results, query=search_query, error=error_msg)

if __name__ == '__main__':
    app.run(debug=True)