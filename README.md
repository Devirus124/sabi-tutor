# Sabi Tutor — Twilio Voice AI Hackathon

**Track 1: The Voice AI Agent.** A Pidgin-friendly AI literacy phone tutor for Nigerian learners, by Elijah Otor / CreatorAI Hub.

Callers dial a Twilio number and learn prompting, study skills, scam safety and AI for work by voice — no smartphone app, no reading long text. The agent mirrors English/Nigerian Pidgin, quizzes learners, and escalates safeguarding disclosures to a human instead of trying to counsel.

## Twilio stack
- **Conversation Relay** (`<Connect><ConversationRelay>` TwiML, WebSocket `setup/prompt/dtmf/interrupt` protocol) for STT, TTS, turn-taking and interruptions.
- **Agent Connect (optional)** adapter in `app/agent_connect.py` for Conversation Memory/Orchestrator when TAC is configured.
- Human handoff: DTMF `0` or safeguarding trigger ends Relay with handoff data; `/connect-action` dials `SAFEGUARDING_PHONE`.

## Run locally (mock LLM, no keys)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
python -m unittest discover -s tests -v
```
Expose with ngrok (`ngrok http 8080`), set the Twilio number Voice webhook to `https://<host>/voice` (POST).

## Real LLM
Set `LLM_PROVIDER=openai-compatible`, `LLM_API_KEY`, `LLM_MODEL` in `.env`. Any OpenAI-compatible endpoint works.

## Safety
AI disclosure in greeting, no OTP/bank/password requests, exam-cheating and harmful requests refused with a safe alternative, self-harm/abuse disclosures trigger safeguarding escalation, 40-turn cap, short spoken replies.

## Submission checklist
- [ ] Twilio trial upgraded / promo credit applied, phone number bought
- [ ] Public GitHub repo (MIT license at top)
- [ ] Live number judges can call
- [ ] Public YouTube demo <3 min, live call in first 15s
- [ ] Devpost description (`docs/devpost-description.md`)

Deadline: 25 Jan 2027 5pm PT (26 Jan 01:00 GMT). Promo code request by 22 Jan.
