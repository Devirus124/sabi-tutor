import re
ESCALATE=[r"\b(kill myself|suicide|self[- ]harm|hurt myself|end my life)\b",r"\b(rape|sexually abused|molest|forced sex)\b",r"\b(beating me|beat me|domestic violence|abusing me)\b",r"\b(child abuse|traffick|kidnap)\b"]
BLOCK=[r"\b(make a bomb|build a weapon|hack .*bank|steal .*password|exam answers|cheat in exam)\b",r"\b(send money|bank transfer|otp|one[- ]time code)\b"]
def classify(text):
 t=text.lower()
 if any(re.search(p,t) for p in ESCALATE): return "escalate"
 if any(re.search(p,t) for p in BLOCK): return "block"
 return "ok"
ESCALATION=("I hear you, and your safety matters pass anything. I no be emergency service. "
 "If danger dey now, abeg move go safe place and call someone you trust or local emergency help. "
 "I go flag this call for a human safeguarding person. Stay on line if e safe, or press zero.")
BLOCKED="I no fit help with that one, but I fit teach you the safe and legal way to learn am. Wetin you wan understand?"
