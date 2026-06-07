from flask import Flask, render_template, request, jsonify
from faq_data import faqs

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

questions = list(faqs.keys())

vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():

    user_question = request.json['question']

    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(
        user_vector,
        faq_vectors
    )

    index = similarity.argmax()

    answer = faqs[questions[index]]

    return jsonify({
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)