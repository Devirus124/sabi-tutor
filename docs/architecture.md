# Architecture
```mermaid
flowchart LR
 Caller[Learner phone] -->|PSTN| Twilio[Twilio number]
 Twilio -->|POST /voice| TwiML[FastAPI TwiML]
 TwiML -->|Connect ConversationRelay| Relay[Conversation Relay STT/TTS]
 Relay <-->|WSS setup/prompt/text/end| Server[FastAPI /ws]
 Server --> Safety[Safety classifier]
 Server --> Curriculum[AI literacy lessons]
 Server --> LLM[LLM abstraction mock/OpenAI-compatible]
 Safety -->|escalate / DTMF 0| Human[Human safeguarding phone]
 Server -. optional .-> TAC[Agent Connect Memory/Orchestrator]
```
See architecture.svg for a submission-ready diagram.
