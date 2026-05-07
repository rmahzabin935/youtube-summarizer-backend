from fastapi import FastAPI
from youtube_transcript_api import YouTubeTranscriptApi
from openai import OpenAI
import os

app = FastAPI()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing")

client = OpenAI(api_key=api_key)
#client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/summarize")
def summarize(video_id: str):
    try:
        #transcript = YouTubeTranscriptApi.get_transcript(video_id)
        #text = " ".join([t["text"] for t in transcript])
        
        #transcript = YouTubeTranscriptApi().fetch(video_id)
        #text = " ".join([chunk["text"] for chunk in transcript])

        transcript = YouTubeTranscriptApi().fetch(video_id, languages=["en"])
        text = " ".join([chunk.text for chunk in transcript])
        

        # Limit text (important!)
        text = text[:4000]

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You summarize YouTube videos clearly."},
                {"role": "user", "content": f"Summarize this YouTube video in bullet points with key insights:\n{text}"}
            ]
        )

        summary = response.choices[0].message.content
        

        return {"summary": summary}

    except Exception as e:
        return {"summary": f"Error: {str(e)}"}