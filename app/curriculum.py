LESSONS={
 "prompting":("Prompting","A good prompt get goal, context, format and example. Example: Explain photosynthesis for a 12-year-old in five short lines, with one everyday example."),
 "safety":("AI safety","Never share password, OTP, bank details or private photo with AI. Check important answers from trusted source."),
 "scams":("Scam spotting","Scam messages dey rush you, promise free money, or ask OTP. Pause, verify sender, no click anyhow link."),
 "study":("Study with AI","Ask AI to quiz you one question at a time, explain your mistake, then give harder question. No copy exam answer."),
 "work":("AI for work","Use AI draft CV, business post or lesson plan, then edit with your own facts. No invent certificate or experience."),
}
def lesson_for(text):
 t=text.lower()
 for k in LESSONS:
  if k in t or (k=="scams" and "scam" in t) or (k=="prompting" and "prompt" in t): return LESSONS[k]
 return None
