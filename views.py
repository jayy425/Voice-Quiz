from django.shortcuts import render
from .models import Result
from gtts import gTTS
from playsound import playsound
import os
import uuid

questions = [
    {"q": "What is the capital of India?", "a": "delhi"},
    {"q": "What is 2 plus 2?", "a": "4"},
    {"q": "What color is the sky?", "a": "blue"},
]

def speak(text):
    filename = f"voice_{uuid.uuid4()}.mp3"
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    playsound(filename)
    os.remove(filename)

def quiz_view(request):
    score = 0

    if request.method == "POST":
        for i, q in enumerate(questions):
            user_answer = request.POST.get(f"q{i}", "").lower()

            if q["a"] in user_answer:
                score += 1

        Result.objects.create(username="User", score=score)

        speak(f"Your final score is {score}")

        return render(request, "result.html", {"score": score})

    return render(request, "quiz.html", {"questions": questions})