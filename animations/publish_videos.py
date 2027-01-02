"""Make a chapter's YouTube videos Public.

It finds the videos by title, from the names of the chapter's .srt files, in the
same way as upload_captions.py. The set-up steps are at the top of that script.
Nothing is changed without --publish, so look at the list first:

    python animations/publish_videos.py chapter-8
    python animations/publish_videos.py chapter-8 --publish

Only the visibility changes. Videos that are already Public are skipped, and so
are ones scheduled to be published later. Publishing can notify subscribers, and
making a video private again doesn't undo that.

Publishing costs about 50 units a video, of YouTube's usual 10,000 a day.
"""
from upload_captions import channel_videos, command, find_video

# YouTube resets any of these that are left out when the visibility is changed
KEEP = ['embeddable', 'license', 'publicStatsViewable', 'selfDeclaredMadeForKids', 'containsSyntheticMedia']


def statuses(youtube, ids):
    """The status of each video, as {id: status}."""
    found = {}
    for i in range(0, len(ids), 50):
        reply = youtube.videos().list(part='status', id=','.join(ids[i:i + 50]), maxResults=50).execute()
        found.update({item['id']: item['status'] for item in reply['items']})
    return found


def make_public(youtube, video, status):
    kept = {name: status[name] for name in KEEP if name in status}
    youtube.videos().update(part='status', body={
        'id': video, 'status': {**kept, 'privacyStatus': 'public'}}).execute()


def run(youtube, files, publish):
    """Go through the files. Returns how many had a problem."""
    videos = channel_videos(youtube)
    found = [find_video(videos, srt) for srt in files]
    problems = found.count(None)
    found = [video for video in found if video]
    status = statuses(youtube, [video for video, _ in found])
    ready = 0
    for video, title in found:
        place = f'"{title}" https://youtu.be/{video}'
        now = status.get(video)
        if not now or now.get('uploadStatus') != 'processed':
            problems += 1
            print(f'{place}: not ready on YouTube ({now["uploadStatus"] if now else "not found"})')
        elif now['privacyStatus'] == 'public':
            print(f'{place}: already Public, skipped')
        elif now.get('publishAt'):
            print(f'{place}: scheduled for {now["publishAt"]}, skipped')
        else:
            if publish:
                make_public(youtube, video, now)
            ready += 1
            print(f'{place}: {now["privacyStatus"].capitalize()}' + (' -> Public' if publish else ', ready'))
    print(f'{ready} {"published" if publish else "ready"}, {problems} with a problem')
    if ready and not publish:
        print('Nothing was changed. Run it again with --publish to make them Public.')
    return problems


if __name__ == '__main__':
    command("Make a chapter's YouTube videos Public.",
            '--publish', 'make the videos Public, not just list them', run)
