from .safety import classify,ESCALATION,BLOCKED
from .curriculum import lesson_for,LESSONS
from .llm import get_llm
SYSTEM="""You are Sabi Tutor, a warm AI literacy phone tutor for Nigerian learners. Mirror English or Nigerian Pidgin. Keep spoken replies under 70 words, one idea, end with one question. Teach prompting, study skills, scam safety and AI for work. Never ask password/OTP/bank details. Never do exam cheating, medical, legal or financial advice; suggest qualified human. If unsure say so. You are AI, not human."""
class Session:
 def __init__(self,call_sid=""): self.call_sid=call_sid; self.history=[{"role":"system","content":SYSTEM}]; self.escalated=False; self.turns=0
class Tutor:
 def __init__(self,llm=None): self.llm=llm or get_llm()
 async def respond(self,session,text):
  session.turns+=1
  if session.turns>40: return "We don learn plenty today. Call back anytime to continue. Bye for now."
  kind=classify(text)
  if kind=="escalate": session.escalated=True; return ESCALATION
  if kind=="block": return BLOCKED
  lesson=lesson_for(text)
  if lesson: return f"{lesson[0]}: {lesson[1]} You wan make I quiz you small?"
  session.history.append({"role":"user","content":text[:1000]})
  try: out=await self.llm.reply(session.history[-10:])
  except Exception: out="Network slow small. Abeg ask me again, or choose: prompting, safety, scams, study, or work."
  session.history.append({"role":"assistant","content":out})
  return out[:700]
GREETING="Welcome to Sabi Tutor, your AI literacy phone tutor. I be AI, no be human. You fit speak English or Pidgin. Wetin you wan learn today: prompting, safety, scams, study, or work?"
