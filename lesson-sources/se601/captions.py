"""Group narration at punctuation and avoid orphaned words."""
import math


def phrases(text):
    words = text.split()
    while words:
        if len(words) <= 11:
            yield words
            return
        ideal = len(words) / math.ceil(len(words)/10)
        def penalty(n):
            punctuation = words[n-1].rstrip('”')
            bonus = 3 if punctuation.endswith(('.', '?', '!')) else 1 if punctuation.endswith(',') else 0
            return abs(n-ideal)-bonus
        n = min(range(5,min(12,len(words)-3)),key=penalty)
        yield words[:n]
        words = words[n:]


def stamp(seconds):
    minutes, ms = divmod(round(seconds*1000), 60000)
    return f'00:{minutes:02}:{ms//1000:02}.{ms%1000:03}'


def scene(text, elapsed, seconds):
    start = elapsed
    count = 0
    for phrase in phrases(text):
        count += len(phrase)
        stop = elapsed + seconds*count/len(text.split())
        yield from [f'{stamp(start)} --> {stamp(stop)}',' '.join(phrase),'']
        start = stop
