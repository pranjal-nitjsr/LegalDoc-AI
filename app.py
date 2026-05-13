from flask import Flask, request, jsonify

app = Flask(__name__)

document_chunks = []


def split_text(text, chunk_size=300):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


def find_relevant_chunks(question):
    question_words = question.lower().split()
    scored_chunks = []

    for chunk in document_chunks:
        score = 0
        chunk_lower = chunk.lower()

        for word in question_words:
            if word in chunk_lower:
                score += 1

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True, key=lambda x: x[0])

    top_chunks = [chunk for score, chunk in scored_chunks[:3]]
    return top_chunks


def generate_answer(question, context_chunks):
    if not context_chunks:
        return "I could not find relevant information in the uploaded document."

    context = " ".join(context_chunks)

    answer = f"""
Based on the uploaded document, the relevant information is:

{context}

Question: {question}

This answer is generated using the retrieved document context.
"""
    return answer


@app.route("/")
def home():
    return "LegalDoc AI is running successfully."


@app.route("/upload", methods=["POST"])
def upload_document():
    data = request.get_json()
    text = data.get("text", "")

    if not text:
        return jsonify({"error": "No document text provided"}), 400

    chunks = split_text(text)
    document_chunks.extend(chunks)

    return jsonify({
        "message": "Document uploaded successfully",
        "total_chunks": len(chunks)
    })


@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.get_json()
    question = data.get("question", "")

    if not question:
        return jsonify({"error": "No question provided"}), 400

    relevant_chunks = find_relevant_chunks(question)
    answer = generate_answer(question, relevant_chunks)

    return jsonify({
        "question": question,
        "retrieved_context": relevant_chunks,
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)
