# generating a netflix style piepline which netflix uses for real world editing scenarios
import string

# open the sample data
def read_sample(subtitles):
    with open(subtitles, "r") as sample_data:
        encoded_data = sample_data.read()
        new_string_file = encoded_data.split("\n\n")
        return new_string_file

def convert_secs(time):
    hours, minutes, leftover = time.split(":")
    seconds, miliseconds = leftover.split(",")
    total = int(hours) * 3600 + int(minutes) * 60 + int(seconds) + int(miliseconds) / 1000
    return total

def parse(blocks, video_id):
    merged_blocks = []
    for r in blocks:
        new_blocks = r.split("\n")
        start, end = new_blocks[1].split(" --> ")
        text = "".join(new_blocks[2:])
        merged = {
            "video_id": video_id,
            "start": convert_secs(start),
            "end": convert_secs(end),
            "text": text
        }
        merged_blocks.append(merged)
    return merged_blocks

# passing the row and time of silences 
def find_silences(rows, time_in_secs):
    threshold = []
    for i in range(1, len(rows)):
        if rows[i]["start"] - rows[i - 1]["end"] < time_in_secs:
            continue
        else:
            threshold.append((rows[i-1]["end"], rows[i]["start"]))
    return threshold

# function for counting all the words inside rows
def count_words(rows):
    total_words = 0
    for i in rows:
        words = i["text"].split()
        total_words += len(words)
    return total_words

# function to return the whole dict which runs the longest
def longest_line(rows):
    best = rows[0]
    for r in range(len(rows)):
        new = rows[r]["end"] - rows[r]["start"]
        longest_run = best["end"] - best["start"]
        if new > longest_run:
            best = rows[r]
    return best

# find the matching word in the text
def find_texts(rows, text):
    searched_list = []
    for r in range(len(rows)):
        if text.lower() in rows[r]["text"].lower():
            searched_list.append(rows[r])
    return searched_list

# converting data into 1 second buckets
def convert_to_buckets(rows):
    buckets = {}
    for r in range(len(rows)):
        first = int(rows[r]["start"])
        # handling the edge case for 5.0 and 5
        if rows[r]["end"] == int(rows[r]["end"]):
            last = int(rows[r]["end"]) - 1
        else:
            last = int(rows[r]["end"])
        for seconds in range(first, last + 1):
            key = (rows[r]["video_id"], seconds)
            if key not in buckets:
                buckets[key] = []
            buckets[key].append(rows[r]["text"])
    return buckets

# building the index search for finding the words matching with the buckets they fall into
def find_index(buckets):
    indexes = {}
    for keys, texts in buckets.items():
        for text in texts:
            for words in text.lower().split():
                clean_word = words.strip(string.punctuation)
                if clean_word not in indexes:
                    indexes[clean_word] = []
                if keys not in indexes[clean_word]:
                    indexes[clean_word].append(keys)
    return indexes

# getting the start point of every sentence from rows
def build_index_rows(rows):
    index = {}
    for row in rows:
        text = row["text"]
        entry = (row["video_id"], row["start"])
        words = text.lower().split()
        for word in words:
            clean_word = word.strip(string.punctuation)
            if clean_word not in index :
                index[clean_word] = []
            if not index[clean_word] or entry != index[clean_word][-1]:
                index[clean_word].append(entry)
    return index

# adding the search layer on top of the rows
# in dicts .get(key, default) gives out the default instead of crashing 
def search(index, word):
    # here left [] as default so that nothing crashes and a [] list comes as output 
    return index.get(word, []) 

# the intersection function
def intersect(a,b):
    new_index = []
    row = 0
    key = 0
    while(row<len(a) and key<len(b)):
        if a[row] < b[key]:
            row += 1
        elif a[row] == b[key]:
            new_index.append(a[row])
            row += 1
            key += 1
        else:
            key += 1
    return new_index
# 2nd search search layer: the intersection
def search_and(index, word1, word2):
    word1 = search(index, word1)
    word2 = search(index, word2)
    both_intersect = intersect(word1, word2)
    return both_intersect

# OR function for returning the either video_id and timestamp where any word is spoken
def either(c, d):
    either_list = []
    start = 0
    start2 = 0
    while(start<len(c) and start2<len(d)):
        if c[start] < d[start2]:
            start += 1
            either_list.append(c[start-1])
        elif c[start] == d[start2]: # the equal case for no duplicates
            start += 1
            start2 += 1
            either_list.append(c[start-1])
        else:
            start2 += 1
            either_list.append(d[start2-1])
    either_list.extend(c[start:])
    either_list.extend(d[start2:])
    return either_list

# now the functionfor searching OR cases for where the words were spoken
def search_or(index, word, word1):
    list1 = search(index, word)
    list2 = search(index, word1)
    either_word = either(list1, list2)
    return either_word

# if the list is empty → return []
# the FIRST item opens the first clip: video = its video, start = end = its second
# for each item AFTER the first:
# if same video AND second == end + 1 → extend: end = second
# else (gap or new video) → append (video, start, end) to result,
# open a new clip at this item
# after the loop: append the last open clip
# return result
def join_clips(seconds):
    clips = []
    if not seconds:
        return clips 
    cur_video, start = seconds[0]
    end = start
    for video, second in seconds[1:]:
        if video == cur_video and second == end + 1:
            end = second
        else:
            # reopening the clip and assigning them using video and seconds from the loop
            clips.append((cur_video, start, end))
            cur_video, start, end = video, second, second
    clips.append((cur_video, start, end))
    return clips

def main():
        blocks = read_sample("sample.srt")
        rows = parse(blocks, "ep1")
        buckets=convert_to_buckets(rows) # (video, second) → texts
        bucket_index = find_index(buckets) # word → [(video, second), ...]
        seconds = search(bucket_index, "hey")
        print(join_clips(seconds))

if __name__ == "__main__":
    main()