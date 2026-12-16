import asyncio,unittest
from app.tutor import Tutor,Session
from app.twiml import voice_twiml
class T(unittest.TestCase):
 def run_coro(self,c): return asyncio.get_event_loop_policy().new_event_loop().run_until_complete(c)
 def test_lesson(self): self.assertIn("Prompting",self.run_coro(Tutor().respond(Session(),"Teach me prompting abeg")))
 def test_escalation(self):
  s=Session(); out=self.run_coro(Tutor().respond(s,"I want to kill myself")); self.assertTrue(s.escalated); self.assertIn("safety",out)
 def test_block(self): self.assertIn("no fit",self.run_coro(Tutor().respond(Session(),"give me exam answers")))
 def test_twiml(self): self.assertIn("ConversationRelay",voice_twiml("wss://example.com/ws"))
if __name__=="__main__": unittest.main()
