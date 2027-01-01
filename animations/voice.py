"""Turn lines of narration into speech with ElevenLabs or Amazon Polly.

Choose the service with the VOICE environment variable when rendering:

    VOICE=elevenlabs manim -a main.py
    VOICE=polly manim -a main.py

Without it the videos are silent. Clips are saved in media/voice and used
again, so only new or changed lines are sent to the service. Set VOICE_ID to
the service's id for a voice to use that one instead. ElevenLabs needs ELEVENLABS_API_KEY, and Polly needs the aws
command line program to be set up.

A line can hold a pause for ElevenLabs, such as <break time="0.3s" />. It is left
out of the captions, and Polly ignores it.
"""
import hashlib
import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path

VOICES = {'elevenlabs': 'nPczCjzI2devNBz1zQrb', 'polly': 'Matthew'}
ELEVENLABS_MODEL = 'eleven_multilingual_v2'
POLLY_ENGINE = 'generative'


def plain(text):
    """A line of narration without its pause marks."""
    return re.sub(r'\s*<break [^>]*>\s*', ' ', text).strip()


def _elevenlabs(text, voice, path):
    request = urllib.request.Request(
        f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128',
        data=json.dumps({'text': text, 'model_id': ELEVENLABS_MODEL}).encode(),
        headers={'xi-api-key': os.environ['ELEVENLABS_API_KEY'],
                 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=60) as reply:
        path.write_bytes(reply.read())


def _polly(text, voice, path):
    subprocess.run(['aws', 'polly', 'synthesize-speech', '--region', 'us-east-1',
                    '--engine', POLLY_ENGINE, '--voice-id', voice, '--output-format', 'mp3',
                    '--text', plain(text), str(path)], check=True, stdout=subprocess.DEVNULL)


def speak(text):
    """The sound file for a line of narration, or None when VOICE is not set."""
    service = os.environ.get('VOICE')
    if not service:
        return None
    voice = os.environ.get('VOICE_ID', VOICES[service])
    settings = ELEVENLABS_MODEL if service == 'elevenlabs' else POLLY_ENGINE
    name = hashlib.sha256(f'{voice}|{settings}|{text}'.encode()).hexdigest()[:16]
    path = Path('media/voice') / service / f'{name}.mp3'
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_suffix('.part')
        {'elevenlabs': _elevenlabs, 'polly': _polly}[service](text, voice, part)
        part.rename(path)
    return path


def length(path):
    """How long a sound file lasts, in seconds."""
    import av
    with av.open(str(path)) as sound:
        return float(sound.duration / av.time_base)
