from flask import Flask, render_template, request, Response, stream_with_context
import anthropic
import json

app = Flask(__name__)
client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are an expert resume writer and career coach specializing in tailoring resumes and cover letters for specific job descriptions. Your output is always clean, professional markdown.

Given a job description and a candidate's background, you will:
1. Write a tailored resume that highlights the most relevant experience, skills, and accomplishments for the role
2. Write a compelling cover letter that connects the candidate's background to the employer's needs

Rules:
- Use strong action verbs and quantify achievements wherever possible
- Mirror keywords and phrases from the job description naturally
- Keep the resume to one page worth of content (use concise bullet points)
- The cover letter should be 3–4 paragraphs: hook, relevant experience, why this company, call to action
- Do not invent experience or credentials not present in the candidate's background
- Format the resume with clear sections: Summary, Experience, Skills, Education

Output format — use these EXACT markers with no surrounding text:
<<<RESUME>>>
[full tailored resume in markdown]
<<<COVER_LETTER>>>
[full cover letter in markdown]"""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    job_description = data.get("job_description", "").strip()
    candidate_background = data.get("candidate_background", "").strip()

    if not job_description or not candidate_background:
        return {"error": "Both job description and candidate background are required."}, 400

    def event_stream():
        try:
            with client.messages.stream(
                model="claude-opus-4-7",
                max_tokens=4000,
                thinking={"type": "adaptive"},
                system=[{
                    "type": "text",
                    "text": SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"}
                }],
                messages=[{
                    "role": "user",
                    "content": (
                        f"**Job Description:**\n{job_description}\n\n"
                        f"**Candidate Background:**\n{candidate_background}"
                    )
                }],
            ) as stream:
                for text in stream.text_stream:
                    yield f"data: {json.dumps({'text': text})}\n\n"
            yield 'data: {"done": true}\n\n'
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return Response(
        stream_with_context(event_stream()),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
