"""Optional Twilio Agent Connect (TAC) mode.
Install: pip install "twilio-agent-connect[server]"
TAC handles ConversationRelay plumbing + Conversation Memory/Orchestrator when configured.
Direct ConversationRelay in server.py is the default hackathon path and needs no TAC account setup.
"""
from .tutor import SYSTEM
def build_tac_server():
 from tac import TAC,TACConfig
 from tac.channels.voice import VoiceChannel
 from tac.server import TACFastAPIServer
 tac=TAC(config=TACConfig.from_env()); voice=VoiceChannel(tac)
 @tac.on_message_ready
 async def handle(user_message,context,memory_response=None):
  return SYSTEM+"\nCaller: "+str(user_message)
 return TACFastAPIServer(tac=tac,voice_channel=voice)
