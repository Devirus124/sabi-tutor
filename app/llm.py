import os
class MockLLM:
 async def reply(self,messages):
  last=messages[-1]["content"].lower()
  if "wetin" in last or "abeg" in last: return "Na good question be that. Make we break am small-small: tell me wetin you wan use AI do today?"
  return "Good question. Let us take it step by step. What would you like to use AI for today: study, work, or safety?"
class OpenAICompatible:
 def __init__(self): self.key=os.getenv("LLM_API_KEY",""); self.base=os.getenv("LLM_BASE_URL","https://api.openai.com/v1"); self.model=os.getenv("LLM_MODEL","gpt-4o-mini")
 async def reply(self,messages):
  import httpx
  async with httpx.AsyncClient(timeout=25) as c:
   r=await c.post(self.base+"/chat/completions",headers={"Authorization":f"Bearer {self.key}"},json={"model":self.model,"messages":messages,"max_tokens":220,"temperature":0.4})
   r.raise_for_status(); return r.json()["choices"][0]["message"]["content"]
def get_llm():
 return OpenAICompatible() if os.getenv("LLM_PROVIDER")=="openai-compatible" and os.getenv("LLM_API_KEY") else MockLLM()
