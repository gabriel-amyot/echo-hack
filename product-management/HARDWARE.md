# Hardware Requirements

To build the standalone local voice assistant, you have two main paths: the "Strong Foundation" (Recommended) and the "Budget Build".

## Option 1: The "Strong Foundation" (Recommended)
*Goal: Reliable, 2-4s latency, future-proof for larger models.*
*Approx. Cost: $140 - $180*

| Component | Recommendation | Notes |
| :--- | :--- | :--- |
| **Board** | Raspberry Pi 5 (8GB) | 8GB RAM is crucial for running LLMs + OS + Tools comfortably. |
| **Power** | Official Pi 5 27W USB-C PSU | Ensures stable performance under high load. |
| **Cooling** | Official Active Cooler | Keeps the Pi cool during LLM inference. |
| **Storage** | 128GB A2 MicroSD + USB 3.0 SSD (250GB) | SSD for fast model loading and OS boot. |
| **Mic** | ReSpeaker 2-Mic HAT or Good USB Mic | Reliable wake-word and voice input. |
| **Audio** | Small USB Speakers or I2S DAC + Amp | Clear voice output. |
| **Case** | Argon ONE V3 or Official Case | Good thermals and protection. |

## Option 2: The "Budget Build"
*Goal: Functional, < $100, re-using existing parts.*
*Approx. Cost: $70 - $95*

| Component | Recommendation | Notes |
| :--- | :--- | :--- |
| **Board** | Raspberry Pi 4 Model B (4GB) | Used market. Slower (3-6s response) but works for Phi-3 Mini / Gemma-2 2B. |
| **Power** | Any 5V/3A USB-C Supply | 15W minimum. |
| **Cooling** | Passive Heatsinks | Essential. Add a small fan if possible. |
| **Storage** | 64GB A1/A2 MicroSD | Slower load times but functional. |
| **Mic** | Generic USB Sound Card + Mic | Cheap (<$10), adequate for close-range voice. |
| **Audio** | 3.5mm Aux Speakers | Reuse old computer speakers. |
| **Case** | Basic Plastic / DIY | Ensure airflow. |

## Salvage Strategy (The "Echo Hack")
If you are repurposing an Amazon Echo Dot or Google Home:
- **Case:** Reuse the plastic shell.
- **Speaker:** Reuse the internal driver. You will likely need a small amplifier board (e.g., PAM8302) to drive it from the Pi's GPIO or audio jack.
- **Power:** The Echo Dot power brick is often 12V. **Do not plug 12V into the Pi.** Use a Buck Converter (Step-Down) to convert 12V -> 5V if you want to use the original brick.