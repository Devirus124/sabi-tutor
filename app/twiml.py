from xml.sax.saxutils import escape
def voice_twiml(ws_url,action_url=""):
 a=f' action="{escape(action_url)}"' if action_url else ""
 return f'<?xml version="1.0" encoding="UTF-8"?><Response><Connect{a}><ConversationRelay url="{escape(ws_url)}" language="en-US" transcriptionProvider="deepgram" speechModel="nova-2-general" interruptible="true" dtmfDetection="true"><Parameter name="agent" value="sabi-tutor"/></ConversationRelay></Connect></Response>'
def transfer_twiml(number):
 return f'<?xml version="1.0" encoding="UTF-8"?><Response><Say>Connecting you to a human safeguarding person.</Say><Dial>{escape(number)}</Dial></Response>'
