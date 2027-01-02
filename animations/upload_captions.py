"""Add the .srt files to the YouTube videos as English captions.

Each .srt file goes to the video whose title is its file name, such as
08_14_Strategy (spaces, underscores, capitals and a final .mp4 don't matter).
Nothing is uploaded without --upload, so look at the list first:

    python animations/upload_captions.py chapter-8
    python animations/upload_captions.py chapter-8 --upload

Videos that already have English captions are skipped, apart from the ones
YouTube makes by itself, so it is safe to run again.

To set it up, once:

1. pip install -r requirements.txt
2. In the Google Cloud console, make a project, turn on "YouTube Data API v3",
   and set up the consent screen with yourself as a test user.
3. Make an OAuth client ID of type "Desktop app", and save its JSON file as
   ~/.config/circuit-analysis/client_secret.json

The first run opens a browser to sign in. Use the account that owns the channel.
The sign-in is saved next to the JSON file. Keep both out of the repository.

An upload costs 400 units of YouTube's usual 10,000 a day, and looking for the
captions a video already has costs 50, so about 22 videos fit in a day.
"""
import argparse
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = Path.home() / '.config' / 'circuit-analysis'
SECRET = CONFIG / 'client_secret.json'
TOKEN = CONFIG / 'youtube_token.json'
SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl']


def key(title):
    """A title or file name with only its letters and digits, to compare them."""
    return re.sub(r'[\W_]', '', re.sub(r'\.mp4$', '', title.strip(), flags=re.I)).lower()


def sign_in():
    """The YouTube service, signed in as the owner of the channel."""
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    login = Credentials.from_authorized_user_file(TOKEN, SCOPES) if TOKEN.exists() else None
    if login and not login.valid:
        try:
            login.refresh(Request())
        except RefreshError:  # a test project's sign-in ends after a week
            login = None
    if not login:
        if not SECRET.exists():
            sys.exit(f'{SECRET} is missing. The set-up steps are at the top of this script.')
        login = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0)
    # Only the owner can read the saved sign-in
    TOKEN.unlink(missing_ok=True)
    with os.fdopen(os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as file:
        file.write(login.to_json())
    return build('youtube', 'v3', credentials=login)


def channel_videos(youtube):
    """Every video on the channel, as {key of its title: [(id, title), ...]}."""
    channels = youtube.channels().list(part='snippet,contentDetails', mine=True).execute().get('items')
    if not channels:
        sys.exit(f'That account has no YouTube channel. Delete {TOKEN} and sign in with the right one.')
    print('Channel:', channels[0]['snippet']['title'])
    uploads = channels[0]['contentDetails']['relatedPlaylists']['uploads']
    videos = {}
    request = youtube.playlistItems().list(part='snippet', playlistId=uploads, maxResults=50)
    while request:
        reply = request.execute()
        for item in reply['items']:
            title = item['snippet']['title']
            videos.setdefault(key(title), []).append((item['snippet']['resourceId']['videoId'], title))
        request = youtube.playlistItems().list_next(request, reply)
    return videos


def find_video(videos, srt):
    """The (id, title) of the one video named after a file, or None after saying why not."""
    found = videos.get(key(srt.stem), [])
    if len(found) == 1:
        return found[0]
    print(f'{srt.stem}: ' + ('no video has this title' if not found else
          'more than one video has this title: ' + ', '.join(v for v, _ in found)))
    return None


def has_captions(youtube, video):
    """Whether a video has English captions that YouTube didn't make by itself."""
    tracks = youtube.captions().list(part='snippet', videoId=video).execute()['items']
    return any(t['snippet']['language'].lower().split('-')[0] == 'en'
               and t['snippet']['trackKind'].lower() != 'asr' for t in tracks)


def add_captions(youtube, video, srt):
    from googleapiclient.http import MediaFileUpload
    youtube.captions().insert(
        part='snippet',
        body={'snippet': {'videoId': video, 'language': 'en', 'name': '', 'isDraft': False}},
        media_body=MediaFileUpload(str(srt), mimetype='application/octet-stream')).execute()


def run(youtube, files, upload):
    """Go through the files. Returns how many had a problem."""
    videos = channel_videos(youtube)
    ready = problems = 0
    for srt in files:
        found = find_video(videos, srt)
        if not found:
            problems += 1
            continue
        video, title = found
        place = f'{srt.stem} -> "{title}" https://youtu.be/{video}'
        if has_captions(youtube, video):
            print(f'{place}: already has captions, skipped')
            continue
        if upload:
            add_captions(youtube, video, srt)
        ready += 1
        print(f'{place}: ' + ('captions added' if upload else 'ready'))
    print(f'{ready} {"added" if upload else "ready"}, {problems} with a problem')
    if ready and not upload:
        print('Nothing was uploaded. Run it again with --upload to add them.')
    return problems


def command(description, flag, flag_help, run):
    """Read the command line, sign in, and run. publish_videos.py uses it too."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('chapters', nargs='+', help='folders in animations, such as chapter-8')
    parser.add_argument(flag, dest='change', action='store_true', help=flag_help)
    args = parser.parse_args()
    files = []
    for chapter in args.chapters:
        found = sorted((HERE / chapter / 'media/videos/main/1080p30').glob('*.srt'))
        if not found:
            sys.exit(f'There are no .srt files for {chapter}.')
        files += found
    try:
        from googleapiclient.errors import HttpError
        youtube = sign_in()
    except ImportError as error:
        sys.exit(f'{error}. Run: pip install -r requirements.txt')
    try:
        problems = run(youtube, files, args.change)
    except HttpError as error:
        sys.exit(f'YouTube refused: {error.reason}\n'
                 'If this is the daily limit, run the same command again tomorrow.')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    command('Add the .srt files to the YouTube videos as English captions.',
            '--upload', 'add the captions, not just list them', run)
