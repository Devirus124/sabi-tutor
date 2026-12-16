import os,json
from fastapi import FastAPI,WebSocket,Request,Response
from .tutor import Tutor,Session,GREETING
from .twiml import voice_twiml,transfer_twiml
app=FastAPI(title="Sabi Tutor - Twilio Voice AI")
tutor=Tutor(); sessions={}
@app.get("/health")
def health(): return {"ok":True,"agent":"sabi-tutor"}
@app.post("/voice")
async def voice(request:Request):
 host=request.headers.get("host","localhost")
 return Response(voice_twiml(f"wss://{host}/ws",f"https://{host}/connect-action"),media_type="application/xml")
@app.post("/connect-action")
async def connect_action(request:Request):
 form=await request.form(); sid=form.get("CallSid",""); s=sessions.pop(sid,None)
 if s and s.escalated and os.getenv("SAFEGUARDING_PHONE"):
  return Response(transfer_twiml(os.getenv("SAFEGUARDING_PHONE")),media_type="application/xml")
 return Response('<?xml version="1.0"?><Response><Say>Thank you for learning with Sabi Tutor.</Say></Response>',media_type="application/xml")
@app.websocket("/ws")
async def ws(websocket:WebSocket):
 await websocket.accept(); session=Session()
 await websocket.send_json({"type":"text","token":GREETING,"last":True})
 while True:
  try: msg=json.loads(await websocket.receive_text())
files["LICENSE"]="MIT License

Copyright (c) 2026 Elijah Otor

Permission is hereby granted, free of charge, to any person obtaining a copy of this software, to deal in the Software without restriction, subject to including this notice. THE SOFTWARE IS PROVIDED AS IS, WITHOUT WARRANTY OF ANY KIND.
"
  except Exception: break
  if msg.get("type")=="setup":
   session.call_sid=msg.get("callSid",""); sessions[session.call_sid]=session
  elif msg.get("type")=="prompt" and msg.get("last",True):
   reply=await tutor.respond(session,msg.get("voicePrompt",""))
   await websocket.send_json({"type":"text","token":reply,"last":True})
   if session.escalated:
    await websocket.send_json({"type":"end","handoffData":json.dumps({"reason":"safeguarding","callSid":session.call_sid})}); break
  elif msg.get("type")=="dtmf" and msg.get("digit")=="0":
   session.escalated=True
   await websocket.send_json({"type":"text","token":"I dey connect you to human support.","last":True})
   await websocket.send_json({"type":"end","handoffData":json.dumps({"reason":"caller-requested-human"})}); break
  elif msg.get("type")=="interrupt":
   continue
