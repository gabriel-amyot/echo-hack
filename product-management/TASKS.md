# Project Tasks

## Active
- [ ] **Architecture Upgrade:** Shift from Web-Grok to Local-Ollama (Phi-3/Gemma).
- [ ] **Hardware Spec:** Define clear "Budget" vs "Performance" hardware lists.
- [ ] **Agent Implementation:** Create Python agent for LLM + Tools (Weather, Spotify, Search).
- [ ] **Installation:** Create setup scripts for the new architecture.

## Backlog
- [ ] **Wake Word Integration:** Connect `speech_recognition` to the `agent.py` loop.
- [ ] **Spotify Auth:** Simplify the Spotify OAuth flow for headless devices.
- [ ] **TTS Quality:** Investigate better offline TTS than `espeak`/`pyttsx3` (e.g., Piper).
- [ ] **Hardware Assembly:** 3D print mounts for Pi inside Echo Dot case.

## Completed
- [x] **PoC (Mac):** Grok web automation via Selenium.
- [x] **PoC (Pi):** Headless Selenium setup with Xvfb.
