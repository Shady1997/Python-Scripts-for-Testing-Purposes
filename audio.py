import pyttsx3
import base64

# ====================================================================================================
# PART 1 — Simple, Instant Voice Output
# ====================================================================================================
# This section instantly speaks the phrase “Hello Shady” with no delays or extra logic.
# It demonstrates the basic use of the pyttsx3 library for quick voice output.

def speak_and_export(text, voice_id=None, speed=150, audio_filename="hello_shady.wav", base64_filename="audio.txt"):
    """
    Speaks the given text, saves it as WAV, and exports Base64-encoded audio to a text file.
    """
    # Initialize TTS engine
    engine = pyttsx3.init()
    if voice_id:
        engine.setProperty("voice", voice_id)
    engine.setProperty("rate", speed)

    # Save spoken text to WAV
    engine.save_to_file(text, audio_filename)
    engine.runAndWait()
    engine.stop()

    print(f"✅ Audio saved as: {audio_filename}")

    # Convert WAV to Base64
    with open(audio_filename, "rb") as f:
        audio_bytes = f.read()
        audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")

    # Save Base64 string to text file
    with open(base64_filename, "w", encoding="utf-8") as f:
        f.write(audio_base64)

    print(f"✅ Base64 saved to: {base64_filename}")
    print(f"🔊 Base64 length: {len(audio_base64)} characters")
    print("📄 Preview:", audio_base64[:200] + "...")

    return audio_base64


# --- Text to Speak ---
text_to_speak = "Hello Shady"

# --- Choose Voice ---
engine_temp = pyttsx3.init()
voices = engine_temp.getProperty("voices")
for idx, v in enumerate(voices):
    print(f"{idx}: {v.name}")
chosen_voice_index = 0  # change to 1 if you prefer another voice
chosen_voice_id = voices[chosen_voice_index].id
engine_temp.stop()

# --- Run ---
speak_and_export(text_to_speak, voice_id=chosen_voice_id, speed=150)



"""
=============================================================================================================================================
PART 2 — Advanced Multi-Part Narration (with pauses)
=============================================================================================================================================
This section (kept for reference) demonstrates how to:
- Narrate a list of text segments sequentially.
- Add pauses between parts.
- Control voice speed, style, and delay.
"""

"""
import pyttsx3
import time

def speak_part(text, voice_id=None, speed=150):
    # Speak a single part of the narration
    engine = pyttsx3.init()
    if voice_id:
        engine.setProperty('voice', voice_id)
    engine.setProperty('rate', speed)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def speak_with_pauses(parts, delays, voice_id=None, speed=150):
    # Speak multiple parts with defined delays between each part
    print("⏳ Waiting 5 seconds before starting narration...")
    time.sleep(5)
    for i, (part, delay) in enumerate(zip(parts, delays)):
        print(f"🗣️ Speaking part {i+1}: {part[:60]}...")
        speak_part(part, voice_id, speed)
        print(f"✅ Done part {i+1}")
        time.sleep(delay)

# Narration content
narration_parts = [
    \"\"\"Cut through the noise and connect where it counts — with RiCH Engage, 
    the all-in-one customer engagement platform built to deliver personalized, 
    data-driven campaigns that drive real results.

    From SMS and WhatsApp to Email and Voice, effortlessly engage customers 
    across every channel with consistent, impactful messaging.

    Build unified customer profiles, automate multi-touch journeys, 
    segment with precision, and optimize in real-time — all while keeping 
    your data secure with enterprise-level protection.

    Whether you're aiming to boost customer loyalty, improve ROI, or reduce 
    marketing costs, RiCH Engage empowers your team to do more — smarter, 
    faster, and at scale.

    Ready to transform your customer engagement strategy?

    Let’s start.\"\"\",

    "Now we will navigate to https://engage.rich.sa/ and login with valid credentials provided by RiCH Engage admin.",
    "Now we will navigate to campaigns page where we can create new campaign and press Create New Campaign button.",
    "Fill campaign name — it's mandatory — and you can add campaign description, then click Create Campaign button.",
    "Choose campaign type, which can be Segment Campaign, Event Campaign, or Date Campaign. I will choose Segment Campaign and click Next button.",
    "Now I will choose segment from the list. Also, you can add a filter and choose frequency, then click Next Stage button.",
    \"\"\"Now I will build the workflow. We can add many channels like SMS, AI Voice Call, IVR Voice Call, WhatsApp, 
    Email, Survey, and Push Notifications. Also, you can add a time window or fixed delay after any channel, 
    and flow controls like True or False branches or multi-branches.\"\"\",
    "Now I will add Email channel.",
    "Click Email channel. You can see here we have one unsubscribed customer, so you can choose to send anyway or skip him.",
    "Also, you can add conditions to this channel from the dropdown list.",
    "Now click Next Stage button to configure this email content.",
    "Now I will choose account, language, and content type. Then add title and body for this email.",
    "Content type can be plain text or HTML, and language can be Arabic or English.",
    "Notice: account here shall be configured from Message Settings page on the side menu.",
    "Also, you can click Preview to see how the email will appear to the customer.",
    "If the email body contains links, you can check the box to enable URL click tracking and enable URL shortening if you want.",
    "Now I will click Done button.",
    "Now I will click Next Stage button.",
    \"\"\"From this page, I can set a goal for this campaign — or make it without a goal.
    I will choose the goal to achieve 'Service Activation' event by the customer.
    If the customer performs this event, they will be marked converted and exit the campaign.\"\"\",
    "Now click Next Stage button.",
    "From this page, you can review campaign details. Then click Start Campaign.",
    \"\"\"I will receive the email now to my inbox, and from this email I can click the unsubscribe link if I don't want to 
    receive future emails from RiCH Engage.\"\"\",
    "You can visit RiCH Engage through https://engage.rich.sa/"
]

# Corresponding delays (in seconds)
delays = [
    0, 10, 10, 10, 10, 10, 10, 10, 10, 10,
    10, 15, 10, 10, 10, 10, 10, 10, 15, 10,
    15, 20, 10
]

# Choose voice
engine_temp = pyttsx3.init()
voices = engine_temp.getProperty('voices')
engine_temp.stop()

print("🎤 Available voices:")
for idx, voice in enumerate(voices):
    print(f"{idx}: {voice.name} ({voice.languages})")

# Select voice index
chosen_voice_index = 0
chosen_voice_id = voices[chosen_voice_index].id

# Start narration with 5-sec wait
speak_with_pauses(narration_parts, delays, voice_id=chosen_voice_id, speed=150)
"""
